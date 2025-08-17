from __future__ import annotations

import os
import time
import random
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class TextResponse:
    text: str
    raw: Any
    usage: Dict[str, Any]
    finish_reason: Optional[str]
    safety: Optional[str]


class GeminiTextProvider:
    def __init__(self, model_name: str):
        import google.generativeai as genai
        api_key = os.environ.get("GOOGLE_API_KEY", "")
        genai.configure(api_key=api_key)
        self._model = genai.GenerativeModel(model_name)

    def generate(self, prompt: str, response_mime_type: Optional[str] = None, response_schema: Optional[dict] = None, max_retries: int = 5) -> TextResponse:
        generation_config = None
        if response_mime_type or response_schema:
            generation_config = {"response_mime_type": response_mime_type or None, "response_schema": response_schema or None}
        
        retry_count = 0
        while True:
            try:
                if generation_config:
                    resp = self._model.generate_content(prompt, generation_config=generation_config)
                else:
                    resp = self._model.generate_content(prompt)
                break
            except Exception as e:
                retry_count += 1
                if retry_count > max_retries:
                    raise
                
                # Check if it's a rate limit error
                if "429" in str(e) or "quota" in str(e).lower() or "rate limit" in str(e).lower():
                    # Exponential backoff with jitter
                    sleep_time = min(60, (2 ** retry_count) + random.uniform(0, 1))
                    print(f"Rate limit hit. Retrying in {sleep_time:.1f} seconds... (Attempt {retry_count}/{max_retries})")
                    time.sleep(sleep_time)
                else:
                    # For other errors, just retry with a small delay
                    time.sleep(1)
                    print(f"Error: {e}. Retrying... (Attempt {retry_count}/{max_retries})")
        
        # extract
        text = ""
        try:
            text = resp.text or ""
        except Exception:
            pass
        
        usage = {}
        try:
            usage_meta = getattr(resp, "usage_metadata", None)
            if usage_meta:
                usage = {
                    "prompt_tokens": getattr(usage_meta, "prompt_token_count", None),
                    "candidates_tokens": getattr(usage_meta, "candidates_token_count", None),
                    "total_tokens": getattr(usage_meta, "total_token_count", None),
                }
        except Exception:
            usage = {}
        
        finish_reason = None
        safety = None
        try:
            if resp.candidates:
                finish_reason = getattr(resp.candidates[0], "finish_reason", None)
                safety = str(getattr(resp.candidates[0], "safety_ratings", None))
        except Exception:
            pass
        
        return TextResponse(text=text, raw=resp, usage=usage, finish_reason=finish_reason, safety=safety)


class GroqTextProvider:
    def __init__(self, model_name: str):
        from groq import Groq
        self._client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self._model = model_name

    def generate(self, prompt: str, response_mime_type: Optional[str] = None, response_schema: Optional[dict] = None, max_retries: int = 5) -> TextResponse:
        request: Dict[str, Any] = {
            "model": self._model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.1,  # Lower temperature for more consistent output
            "max_tokens": 1024,
        }
        
        if response_mime_type == "application/json" and response_schema is not None:
            # Groq JSON mode - add clearer instructions in system message
            request["messages"].insert(0, {
                "role": "system",
                "content": "You are a helpful assistant that always responds with valid JSON. Your response must be a JSON object with 'explanation' and 'answer' keys."
            })
            request["response_format"] = {"type": "json_object"}
        
        retry_count = 0
        while True:
            try:
                resp = self._client.chat.completions.create(**request)
                break
            except Exception as e:
                retry_count += 1
                if retry_count > max_retries:
                    raise
                
                # Check if it's a rate limit error
                if "429" in str(e) or "quota" in str(e).lower() or "rate limit" in str(e).lower():
                    # Exponential backoff with jitter
                    sleep_time = min(60, (2 ** retry_count) + random.uniform(0, 1))
                    print(f"Rate limit hit. Retrying in {sleep_time:.1f} seconds... (Attempt {retry_count}/{max_retries})")
                    time.sleep(sleep_time)
                else:
                    # For other errors, just retry with a small delay
                    time.sleep(1)
                    print(f"Error: {e}. Retrying... (Attempt {retry_count}/{max_retries})")
        choice = resp.choices[0]
        text = choice.message.content or ""
        
        usage = {
            "prompt_tokens": getattr(resp.usage, "prompt_tokens", None),
            "completion_tokens": getattr(resp.usage, "completion_tokens", None),
            "total_tokens": getattr(resp.usage, "total_tokens", None),
        }
        
        finish_reason = getattr(choice, "finish_reason", None)
        return TextResponse(text=text, raw=resp, usage=usage, finish_reason=finish_reason, safety=None)


def get_text_provider(provider: str, model_name: str):
    provider = provider.lower()
    if provider == "gemini":
        return GeminiTextProvider(model_name)
    if provider == "groq":
        return GroqTextProvider(model_name)
    raise ValueError(f"Unknown provider: {provider}")
