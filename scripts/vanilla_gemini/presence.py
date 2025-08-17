from __future__ import annotations

import os
import time
from pathlib import Path
import json
from statistics import mean
from typing import List

import pandas as pd
import re
import logging


def _normalize_yes_no(text: str) -> str:
    if not isinstance(text, str):
        return "no"
    lower = text.strip().lower()
    match = re.search(r"\b(yes|no)\b", lower)
    if match:
        return match.group(1)
    # fallback: inspect first token without punctuation
    first = (lower.split() + [""])[0]
    first = re.sub(r"[^a-z]", "", first)
    if first == "yes":
        return "yes"
    if first == "no":
        return "no"
    return "no"


def _extract_yes_no(text: str):
    if not isinstance(text, str):
        return None
    m = re.search(r"\b(yes|no)\b", text.strip().lower())
    return m.group(1) if m else None


def _load_image_bytes(image_path: Path) -> bytes:
    with open(image_path, "rb") as f:
        return f.read()


def _generate_with_backoff(provider, prompt: str, image_bytes: bytes, response_mime_type=None, response_schema=None, max_retries: int = 5, base_delay: float = 2.0):
    attempt = 0
    last_exc = None
    while attempt <= max_retries:
        try:
            return provider.generate(prompt, image_bytes, response_mime_type, response_schema)
        except Exception as e:
            msg = str(e)
            last_exc = e
            # Parse retry_delay seconds if provided
            if ("429" in msg or "ResourceExhausted" in msg or "rate_limit" in msg):
                import re as _re
                m = _re.search(r"retry_delay\s*\{\s*seconds:\s*(\d+)\s*\}", msg)
                if m:
                    delay = int(m.group(1))
                else:
                    delay = base_delay * (2 ** attempt)
                logging.warning(f"LLM quota/backoff: sleeping {delay}s before retry (attempt {attempt+1}/{max_retries})")
                time.sleep(delay)
                attempt += 1
                continue
            # Other transient errors: exponential backoff up to max_retries
            delay = base_delay * (2 ** attempt)
            logging.warning(f"LLM error: {e}. Backing off {delay:.1f}s (attempt {attempt+1}/{max_retries})")
            time.sleep(delay)
            attempt += 1
    # Exhausted retries
    raise last_exc if last_exc else RuntimeError("LLM call failed with unknown error")


def _predict_presence_batch(
    provider,
    image_paths: List[Path],
    questions: List[str],
) -> List[dict]:
    records: List[dict] = []
    for img_path, q in zip(image_paths, questions):
        img_bytes = _load_image_bytes(img_path)
        # Vanilla: no rulebook; minimal preamble retained from dataset question
        # Ask strictly for yes/no
        prompt = (
            f"{q}\n\n"
            "Answer with only 'yes' or 'no'."
        )
        start_ts = time.time()
        try:
            response = _generate_with_backoff(
                provider,
                prompt,
                img_bytes,
            )
            latency_s = time.time() - start_ts
            text = response.text
            prompt_tokens = response.usage.get("prompt_tokens") if response.usage else None
            out_tokens = response.usage.get("completion_tokens") or response.usage.get("candidates_tokens") if response.usage else None
            total_tokens = response.usage.get("total_tokens") if response.usage else None
            finish_reason = response.finish_reason
            safety = response.safety
            norm = _normalize_yes_no(text)
            records.append({
                "question": q,
                "image": str(img_path.name),
                "raw_text": text,
                "model_prediction": norm,
                "model_explanation": None,
                "latency_s": latency_s,
                "input_image_bytes": len(img_bytes),
                "prompt_tokens": prompt_tokens,
                "output_tokens": out_tokens,
                "total_tokens": total_tokens,
                "finish_reason": finish_reason,
                "safety": str(safety) if safety is not None else None,
                "structured_json": None,
                "exception": None,
            })
        except Exception as e:
            # Continue-on-error per item; record exception, leave prediction empty
            latency_s = time.time() - start_ts
            err_name = type(e).__name__
            err_msg = str(e)
            logging.error(f"Presence call failed for {img_path.name}: {err_name}: {err_msg}")
            records.append({
                "question": q,
                "image": str(img_path.name),
                "raw_text": "",
                "model_prediction": None,
                "model_explanation": None,
                "latency_s": latency_s,
                "input_image_bytes": len(img_bytes),
                "prompt_tokens": None,
                "output_tokens": None,
                "total_tokens": None,
                "finish_reason": None,
                "safety": None,
                "structured_json": None,
                "exception": f"{err_name}: {err_msg}",
            })
    return records


def _predict_presence_batch_json(
    provider,
    image_paths: List[Path],
    questions: List[str],
    max_empty_retries: int = 5,
    empty_retry_sleep: float = 2.0,
    strict_errors: bool = True,
) -> List[dict]:
    records: List[dict] = []
    for img_path, q in zip(image_paths, questions):
        img_bytes = _load_image_bytes(img_path)
        # Vanilla: no rulebook; minimal preamble retained from dataset question
        # Structured output: ask for JSON with explanation and answer
        prompt = (
            f"{q}\n\n"
            "Return JSON with keys 'explanation' and 'answer'. "
            "The 'answer' must be exactly 'yes' or 'no'."
        )
        start_ts = time.time()
        try:
            logging.info(f"[Presence] Generating for {img_path.name} (structured JSON)")
            raw_text = ""
            attempts = 0
            while True:
                response = _generate_with_backoff(
                    provider,
                    prompt,
                    img_bytes,
                    response_mime_type="application/json",
                    response_schema={
                        "type": "object",
                        "properties": {
                            "explanation": {"type": "string"},
                            "answer": {"type": "string"},
                        },
                        "required": ["explanation", "answer"],
                    },
                )
                latency_s = time.time() - start_ts
                text = response.text
                prompt_tokens = response.usage.get("prompt_tokens") if response.usage else None
                out_tokens = response.usage.get("completion_tokens") or response.usage.get("candidates_tokens") if response.usage else None
                total_tokens = response.usage.get("total_tokens") if response.usage else None
                finish_reason = response.finish_reason
                safety = response.safety
                
                # Check for empty response and retry if needed
                if not text or len(text.strip()) == 0:
                    attempts += 1
                    if attempts <= max_empty_retries:
                        logging.warning(f"Empty response for {img_path.name}, retrying in {empty_retry_sleep}s (attempt {attempts}/{max_empty_retries})")
                        time.sleep(empty_retry_sleep)
                        continue
                    else:
                        logging.error(f"Empty response for {img_path.name} after {max_empty_retries} retries")
                        if strict_errors:
                            raise ValueError(f"Empty response for {img_path.name} after {max_empty_retries} retries")
                        # If not strict, record as empty and continue
                        records.append({
                            "question": q,
                            "image": str(img_path.name),
                            "raw_text": "",
                            "model_prediction": None,
                            "model_explanation": None,
                            "latency_s": latency_s,
                            "input_image_bytes": len(img_bytes),
                            "prompt_tokens": prompt_tokens,
                            "output_tokens": out_tokens,
                            "total_tokens": total_tokens,
                            "finish_reason": finish_reason,
                            "safety": str(safety) if safety is not None else None,
                            "structured_json": None,
                            "exception": f"Empty response after {max_empty_retries} retries",
                        })
                        break
                
                # Non-empty response received
                raw_text = text
                break
            
            if raw_text:
                # Parse JSON
                try:
                    parsed = json.loads(raw_text)
                    explanation = parsed.get("explanation", "")
                    answer = parsed.get("answer", "")
                    norm = _normalize_yes_no(answer)
                    records.append({
                        "question": q,
                        "image": str(img_path.name),
                        "raw_text": raw_text,
                        "model_prediction": norm,
                        "model_explanation": explanation,
                        "latency_s": latency_s,
                        "input_image_bytes": len(img_bytes),
                        "prompt_tokens": prompt_tokens,
                        "output_tokens": out_tokens,
                        "total_tokens": total_tokens,
                        "finish_reason": finish_reason,
                        "safety": str(safety) if safety is not None else None,
                        "structured_json": raw_text,
                        "exception": None,
                    })
                except json.JSONDecodeError as je:
                    # Fallback: extract yes/no from raw text
                    norm = _normalize_yes_no(raw_text)
                    records.append({
                        "question": q,
                        "image": str(img_path.name),
                        "raw_text": raw_text,
                        "model_prediction": norm,
                        "model_explanation": None,
                        "latency_s": latency_s,
                        "input_image_bytes": len(img_bytes),
                        "prompt_tokens": prompt_tokens,
                        "output_tokens": out_tokens,
                        "total_tokens": total_tokens,
                        "finish_reason": finish_reason,
                        "safety": str(safety) if safety is not None else None,
                        "structured_json": raw_text,
                        "exception": f"JSON parse error: {je}",
                    })
        except Exception as e:
            # Continue-on-error per item; record exception, leave prediction empty
            latency_s = time.time() - start_ts
            err_name = type(e).__name__
            err_msg = str(e)
            logging.error(f"Presence call failed for {img_path.name}: {err_name}: {err_msg}")
            if strict_errors and "Empty response" not in err_msg:
                raise
            records.append({
                "question": q,
                "image": str(img_path.name),
                "raw_text": "",
                "model_prediction": None,
                "model_explanation": None,
                "latency_s": latency_s,
                "input_image_bytes": len(img_bytes),
                "prompt_tokens": None,
                "output_tokens": None,
                "total_tokens": None,
                "finish_reason": None,
                "safety": None,
                "structured_json": None,
                "exception": f"{err_name}: {err_msg}",
            })
    return records


def run_presence_subset(
    provider,
    in_csv_path: Path,
    images_dir: Path,
    out_csv_path: Path,
    metrics_log_csv_path: Path | None = None,
    metrics_summary_json_path: Path | None = None,
    structured_output: bool = False,
    resume: bool = False,
    checkpoint_interval: int | None = None,
    max_empty_retries: int = 5,
    empty_retry_sleep: float = 2.0,
    strict_errors: bool = True,
    dev_mode: bool = False,
    dev_limit: int = 5,
    sleep_seconds: float = 2.0,
) -> None:
    df = pd.read_csv(in_csv_path)
    if dev_mode:
        df = df.head(dev_limit)

    image_paths = [images_dir / img for img in df["image"].tolist()]
    questions = df["question"].tolist()

    all_records: List[dict] = []

    # Resume support: load previous predictions/metrics and determine start index
    already_done_images = set()
    if resume:
        # Prefer metrics log for accurate completion status
        if metrics_log_csv_path and Path(metrics_log_csv_path).exists():
            try:
                prior_metrics_df = pd.read_csv(metrics_log_csv_path)
                # Completed rows only if we have a non-empty prediction or explicit exception recorded
                completed = prior_metrics_df[(prior_metrics_df.get("model_prediction").astype(str).str.len() > 0) | (prior_metrics_df.get("exception").astype(str).str.len() > 0)]
                for img in completed.get("image", []):
                    already_done_images.add(str(img))
                all_records = prior_metrics_df.to_dict(orient="records")  # type: ignore
            except Exception:
                all_records = []
        # Fallback to predictions CSV; only mark rows with non-null predictions as done
        if Path(out_csv_path).exists():
            try:
                prev = pd.read_csv(out_csv_path)
                if "model_prediction" in prev.columns:
                    have_pred = prev[prev["model_prediction"].astype(str).str.len() > 0]
                    for img in have_pred.get("image", []):
                        already_done_images.add(str(img))
            except Exception:
                pass

    def should_skip(img_name: str) -> bool:
        return img_name in already_done_images

    written_since_checkpoint = 0

    if not structured_output:
        for i in range(len(df)):
            img_name = image_paths[i].name
            if resume and should_skip(img_name):
                continue
            recs = _predict_presence_batch(provider, [image_paths[i]], [questions[i]])
            all_records.extend(recs)
            written_since_checkpoint += 1
            # checkpoint write
            if checkpoint_interval and written_since_checkpoint >= checkpoint_interval:
                tmp_df = df.copy()
                preds = {r["image"]: r["model_prediction"] for r in all_records}
                exps = {r["image"]: r.get("model_explanation") for r in all_records}
                tmp_df["model_prediction"] = [preds.get(img.name) for img in image_paths]
                if any(exps.values()):
                    tmp_df["model_explanation"] = [exps.get(img.name) for img in image_paths]
                tmp_df.to_csv(out_csv_path, index=False)
                if metrics_log_csv_path:
                    pd.DataFrame(all_records).to_csv(metrics_log_csv_path, index=False)
                written_since_checkpoint = 0
            time.sleep(sleep_seconds)
    else:
        # Structured JSON mode
        for i in range(len(df)):
            img_path = image_paths[i]
            if resume and should_skip(img_path.name):
                continue
            recs = _predict_presence_batch_json(
                provider,
                [image_paths[i]],
                [questions[i]],
                max_empty_retries=max_empty_retries,
                empty_retry_sleep=empty_retry_sleep,
                strict_errors=strict_errors,
            )
            all_records.extend(recs)
            written_since_checkpoint += 1
            # checkpoint write
            if checkpoint_interval and written_since_checkpoint >= checkpoint_interval:
                tmp_df = df.copy()
                preds = {r["image"]: r["model_prediction"] for r in all_records}
                exps = {r["image"]: r.get("model_explanation") for r in all_records}
                tmp_df["model_prediction"] = [preds.get(img.name) for img in image_paths]
                if any(exps.values()):
                    tmp_df["model_explanation"] = [exps.get(img.name) for img in image_paths]
                tmp_df.to_csv(out_csv_path, index=False)
                if metrics_log_csv_path:
                    pd.DataFrame(all_records).to_csv(metrics_log_csv_path, index=False)
                written_since_checkpoint = 0
            time.sleep(sleep_seconds)

    # Final write: map predictions by image name to preserve order
    preds = {r["image"]: r["model_prediction"] for r in all_records}
    exps = {r["image"]: r.get("model_explanation") for r in all_records}
    df["model_prediction"] = [preds.get(img.name) for img in image_paths]
    if any(exps.values()):
        df["model_explanation"] = [exps.get(img.name) for img in image_paths]
    df.to_csv(out_csv_path, index=False)

    # Write metrics log
    if metrics_log_csv_path and all_records:
        pd.DataFrame(all_records).to_csv(metrics_log_csv_path, index=False)

    # Write metrics summary
    if metrics_summary_json_path and all_records:
        latencies = [r["latency_s"] for r in all_records if r.get("latency_s") is not None]
        prompt_tok = [r["prompt_tokens"] for r in all_records if r.get("prompt_tokens") is not None]
        out_tok = [r["output_tokens"] for r in all_records if r.get("output_tokens") is not None]
        total_tok = [r["total_tokens"] for r in all_records if r.get("total_tokens") is not None]
        summary = {
            "total_questions": len(df),
            "total_processed": len(all_records),
            "mean_latency_s": mean(latencies) if latencies else None,
            "total_latency_s": sum(latencies) if latencies else None,
            "mean_prompt_tokens": mean(prompt_tok) if prompt_tok else None,
            "mean_output_tokens": mean(out_tok) if out_tok else None,
            "mean_total_tokens": mean(total_tok) if total_tok else None,
            "total_prompt_tokens": sum(prompt_tok) if prompt_tok else None,
            "total_output_tokens": sum(out_tok) if out_tok else None,
            "total_tokens": sum(total_tok) if total_tok else None,
            "errors": len([r for r in all_records if r.get("exception") is not None]),
        }
        with open(metrics_summary_json_path, "w") as f:
            json.dump(summary, f, indent=2)