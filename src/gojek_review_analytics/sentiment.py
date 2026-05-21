from __future__ import annotations

from collections import Counter
from typing import Any

import pandas as pd

try:
    from transformers import pipeline as hf_pipeline
except ImportError:  # pragma: no cover - handled gracefully at runtime
    hf_pipeline = None


POSITIVE_WORDS = {
    "bagus",
    "mantap",
    "cepat",
    "ramah",
    "puas",
    "mudah",
    "suka",
    "hebat",
    "lancar",
    "berhasil",
    "nyaman",
    "terbaik",
}
NEGATIVE_WORDS = {
    "buruk",
    "lambat",
    "error",
    "gagal",
    "jelek",
    "parah",
    "kecewa",
    "mati",
    "susah",
    "ribet",
    "mahal",
    "lemot",
}


class SentimentAnalyzer:
    def __init__(self, model_name: str, device: int = -1) -> None:
        self.model_name = model_name
        self.device = device
        self._pipeline = None

    def _load_pipeline(self):
        if self._pipeline is None:
            if hf_pipeline is None:
                return None
            self._pipeline = hf_pipeline(
                task="sentiment-analysis",
                model=self.model_name,
                tokenizer=self.model_name,
                device=self.device,
            )
        return self._pipeline

    @staticmethod
    def _normalize_label(label: str) -> str:
        normalized = label.lower()
        if normalized in {"positive", "pos", "label_2"}:
            return "positive"
        if normalized in {"negative", "neg", "label_0"}:
            return "negative"
        return "neutral"

    @staticmethod
    def _keyword_fallback(text: str) -> dict[str, Any]:
        tokens = Counter(text.lower().split())
        positive_score = sum(tokens[word] for word in POSITIVE_WORDS)
        negative_score = sum(tokens[word] for word in NEGATIVE_WORDS)

        if positive_score > negative_score:
            sentiment = "positive"
            confidence = positive_score / max(positive_score + negative_score, 1)
        elif negative_score > positive_score:
            sentiment = "negative"
            confidence = negative_score / max(positive_score + negative_score, 1)
        else:
            sentiment = "neutral"
            confidence = 0.5 if tokens else 0.0

        return {
            "sentiment": sentiment,
            "sentiment_score": float(confidence),
            "sentiment_label": sentiment.upper(),
            "sentiment_source": "fallback",
        }

    def analyze_text(self, text: object) -> dict[str, Any]:
        normalized_text = "" if text is None or pd.isna(text) else str(text).strip()
        if not normalized_text:
            return {
                "sentiment": "neutral",
                "sentiment_score": 0.0,
                "sentiment_label": "NEUTRAL",
                "sentiment_source": "empty",
            }

        pipeline = self._load_pipeline()
        if pipeline is None:
            return self._keyword_fallback(normalized_text)

        try:
            result = pipeline(normalized_text[:512])[0]
            sentiment = self._normalize_label(str(result.get("label", "neutral")))
            return {
                "sentiment": sentiment,
                "sentiment_score": float(result.get("score", 0.0)),
                "sentiment_label": str(result.get("label", sentiment)).upper(),
                "sentiment_source": "transformers",
            }
        except Exception:
            return self._keyword_fallback(normalized_text)

    def analyze_dataframe(
        self, dataframe: pd.DataFrame, text_column: str = "content_clean"
    ) -> pd.DataFrame:
        if text_column not in dataframe.columns:
            raise ValueError(f"Expected a {text_column} column in the dataframe.")

        predictions = dataframe[text_column].map(self.analyze_text)
        sentiment_frame = pd.DataFrame(list(predictions))
        return pd.concat(
            [dataframe.reset_index(drop=True), sentiment_frame.reset_index(drop=True)],
            axis=1,
        )
