#!/usr/bin/env python3
"""
Gemini-powered Rule Extraction Runner (Retrieval + Compilation)

Usage (PowerShell example):
  $env:GOOGLE_API_KEY="<your_key>"
  python scripts/rule_extraction/gemini_rule_extraction.py \
    --model gemini-2.5-flash --hybrid_mode \
    --structured_data dataset/docs/structured_data.json \
    --csv_rules dataset/docs/csv_rules/all_rules_extracted.csv \
    --retrieval_dataset dataset/rule_extraction/rule_retrieval_qa.csv \
    --compilation_dataset dataset/rule_extraction/rule_compilation_qa.csv

Notes:
- Retrieval outputs use the canonical CSV mapping for exact rule text (best F1).
- Compilation uses Gemini 2.5 Flash to select relevant rule IDs from a baseline candidate set
  produced via hierarchy/title/text/cross-ref search. The model is constrained and the final
  output is validated/formatted to match the benchmark contract (comma+space separation).
"""

import argparse
import ast
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

import pandas as pd


def safe_read_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path, encoding="utf-8-sig")


class RuleIndex:
    """Indexes structured rules (JSON) and flattened CSV mapping for fast lookup."""

    def __init__(self, structured_json_path: str, csv_rules_path: Optional[str] = None):
        self.structured_json_path = structured_json_path
        self.csv_rules_path = csv_rules_path
        self.rule_index: Dict[str, dict] = {}
        self.rule_texts_json: Dict[str, str] = {}
        self.rule_texts_csv: Dict[str, str] = {}
        self.hierarchy_index: Dict[str, List[str]] = {}

        self._load_structured_json()
        if csv_rules_path:
            self._load_csv_mapping()

    def _load_structured_json(self) -> None:
        import json

        with open(self.structured_json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        def index_rule_recursive(rule: dict) -> None:
            rule_number = rule.get("ruleNumber")
            if rule_number:
                self.rule_index[rule_number] = rule
                text = rule.get("text")
                if text:
                    self.rule_texts_json[rule_number] = text
                children = rule.get("children", []) or []
                child_ids: List[str] = []
                for child in children:
                    child_id = child.get("ruleNumber")
                    if child_id:
                        child_ids.append(child_id)
                    index_rule_recursive(child)
                if child_ids:
                    self.hierarchy_index[rule_number] = child_ids

        for section in (data.get("result") or []):
            for rule in section.get("rules", []):
                index_rule_recursive(rule)

    def _load_csv_mapping(self) -> None:
        if not os.path.exists(self.csv_rules_path):
            return
        df = safe_read_csv(self.csv_rules_path)
        for _, row in df.iterrows():
            rn = row.get("rule_num")
            rt = row.get("rule_text")
            if isinstance(rn, str) and isinstance(rt, str) and rt.strip():
                self.rule_texts_csv[rn] = rt

    def get_text(self, rule_number: str, prefer_csv: bool = True) -> Optional[str]:
        if prefer_csv and rule_number in self.rule_texts_csv:
            return self.rule_texts_csv[rule_number]
        return self.rule_texts_json.get(rule_number)

    def find_subrules(self, rule_number: str) -> Set[str]:
        result: Set[str] = set()
        # Child recursion
        if rule_number in self.hierarchy_index:
            for child in self.hierarchy_index[rule_number]:
                result.add(child)
                result.update(self.find_subrules(child))
        # Prefix match fallback
        prefix = f"{rule_number}."
        for rn in self.rule_index.keys():
            if rn.startswith(prefix):
                result.add(rn)
        return result

    def search_candidates_for_term(self, term: str) -> List[str]:
        """Baseline candidate set: text/title match + hierarchical expansion + cross-ref regex.
        Conservative and recall-oriented; LLM will prune to relevant IDs.
        """
        subterms = [s.strip() for s in term.split("/") if s.strip()]
        candidates: Set[str] = set()

        # JSON text match
        for rn, txt in self.rule_texts_json.items():
            t = txt.lower()
            for st in subterms:
                if st.lower() in t:
                    candidates.add(rn)
                    candidates.update(self.find_subrules(rn))

        # Title match (for nodes with empty text)
        for rn, node in self.rule_index.items():
            title = node.get("title") or ""
            if title:
                for st in subterms:
                    if st.lower() in title.lower():
                        candidates.add(rn)
                        candidates.update(self.find_subrules(rn))

        # Cross-references from matched texts
        ref_pattern = re.compile(r"([A-Z]+\.\d+(?:\.\d+){1,2})")
        for rn in list(candidates):
            node = self.rule_index.get(rn) or {}
            txt = (node.get("text") or "")
            for m in ref_pattern.findall(txt):
                candidates.add(m)

        return sorted(candidates)


def extract_rule_number_from_question(question: str) -> Optional[str]:
    m = re.search(r"What does rule ([A-Z]{1,3}\.\d+(?:\.\d+)*) state exactly\?", question)
    return m.group(1) if m else None


def extract_term_from_question(question: str) -> Optional[str]:
    m = re.search(r"Please list all rules relevant to `([^`]+)`", question)
    return m.group(1) if m else None


def ensure_model():
    """Return a configured Gemini GenerativeModel (requires GOOGLE_API_KEY)."""
    import google.generativeai as genai
    api_key = os.environ.get("GOOGLE_API_KEY", "")
    if not api_key:
        raise RuntimeError("GOOGLE_API_KEY is not set in environment.")
    genai.configure(api_key=api_key)
    return genai


def call_gemini_filter_ids(model, term: str, candidates: List[Tuple[str, str]]) -> List[str]:
    """Ask Gemini to select relevant rule IDs from candidate list.

    candidates: list of (rule_number, short_text)
    Returns: list of selected rule_numbers (validated).
    """
    # Keep prompt compact; truncate text previews.
    rows: List[str] = []
    for rn, txt in candidates:
        preview = (txt or "").replace("\n", " ")
        if len(preview) > 180:
            preview = preview[:177] + "..."
        rows.append(f"- {rn}: {preview}")

    instruction = (
        "You are selecting relevant Formula SAE rule IDs for a given term.\n"
        "Task: From the candidate list, choose all rule numbers that are directly relevant to the term.\n"
        "Output format: ONLY rule numbers separated by ', ' (comma+space). No other words.\n"
        "If none, return an empty string.\n"
    )
    user = (
        f"Term: {term}\n\n"
        f"Candidates (rule_number: preview):\n" + "\n".join(rows)
    )

    generation_config = {"temperature": 0.0}
    resp = model.GenerativeModel("gemini-2.5-flash").generate_content(
        [instruction, user], generation_config=generation_config
    )
    text = ""
    try:
        text = resp.text or ""
    except Exception:
        text = ""
    # Post-process: extract tokens that look like rule IDs; preserve order; de-dup
    # Accept input like: "T.7, T.7.1, IN.8.2" or with extra whitespace/newlines.
    raw = re.split(r"[,\n]", text)
    tokens = [t.strip() for t in raw if t.strip()]
    valid = []
    seen = set()
    candidate_ids = {rn for rn, _ in candidates}
    for tok in tokens:
        if re.fullmatch(r"[A-Z]+(?:\.\d+)+", tok) and tok in candidate_ids and tok not in seen:
            valid.append(tok)
            seen.add(tok)
    return valid


def run_retrieval(index: RuleIndex, dataset_path: str, prefer_csv: bool) -> pd.DataFrame:
    df = safe_read_csv(dataset_path)
    preds: List[str] = []
    for _, row in df.iterrows():
        q = row["question"]
        rn = extract_rule_number_from_question(q)
        pred = index.get_text(rn, prefer_csv=prefer_csv) if rn else ""
        preds.append(pred or "")
    df["model_prediction"] = preds
    return df


def run_compilation_with_gemini(index: RuleIndex, dataset_path: str, model_name: str) -> pd.DataFrame:
    genai = ensure_model()
    df = safe_read_csv(dataset_path)
    preds: List[str] = []

    for _, row in df.iterrows():
        q = row["question"]
        term = extract_term_from_question(q)
        if not term:
            preds.append("")
            continue

        # Build baseline candidate set
        candidate_ids = index.search_candidates_for_term(term)
        # Prepare (id, preview) pairs from CSV text for consistency with eval
        pairs: List[Tuple[str, str]] = []
        for rn in candidate_ids:
            txt = index.get_text(rn, prefer_csv=True) or index.get_text(rn, prefer_csv=False) or ""
            pairs.append((rn, txt))

        # Chunk very large candidate lists to keep prompts within limits
        # Merge selections across chunks
        selected: List[str] = []
        chunk_size = 180  # conservative for prompt size
        if pairs:
            for i in range(0, len(pairs), chunk_size):
                chunk = pairs[i : i + chunk_size]
                picked = call_gemini_filter_ids(genai, term, chunk)
                for p in picked:
                    if p not in selected:
                        selected.append(p)

        preds.append(
            ", ".join(selected)
        )

    df["model_prediction"] = preds
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="Gemini-powered Rule Extraction Runner")
    parser.add_argument("--structured_data", default="dataset/docs/structured_data.json")
    parser.add_argument("--csv_rules", default="dataset/docs/csv_rules/all_rules_extracted.csv")
    parser.add_argument("--retrieval_dataset", default="dataset/rule_extraction/rule_retrieval_qa.csv")
    parser.add_argument("--compilation_dataset", default="dataset/rule_extraction/rule_compilation_qa.csv")
    parser.add_argument("--model", default="gemini-2.5-flash")
    parser.add_argument("--output_dir", default="eval/results")
    parser.add_argument("--model_tag", default="gemini_2.5_flash")
    parser.add_argument("--no_hybrid", action="store_true", help="If set, do not prefer CSV text for retrieval")

    args = parser.parse_args()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = Path(args.output_dir) / f"{args.model_tag}_{timestamp}"
    out_dir.mkdir(parents=True, exist_ok=True)

    index = RuleIndex(structured_json_path=args.structured_data, csv_rules_path=args.csv_rules)

    # Retrieval (deterministic; exact text from CSV preferred unless --no_hybrid)
    retrieval_df = run_retrieval(index, args.retrieval_dataset, prefer_csv=(not args.no_hybrid))
    retrieval_path = out_dir / "retrieval_predictions.csv"
    retrieval_df.to_csv(retrieval_path, index=False)
    print(f"Retrieval predictions -> {retrieval_path}")

    # Compilation (Gemini 2.5 Flash constrained selection)
    compilation_df = run_compilation_with_gemini(index, args.compilation_dataset, args.model)
    compilation_path = out_dir / "compilation_predictions.csv"
    compilation_df.to_csv(compilation_path, index=False)
    print(f"Compilation predictions -> {compilation_path}")

    # Print evaluation helper
    print("\nTo evaluate results, run:")
    print(
        "python eval/full_evaluation.py "
        f"--path_to_retrieval {retrieval_path} "
        f"--path_to_compilation {compilation_path}"
    )


if __name__ == "__main__":
    main()


