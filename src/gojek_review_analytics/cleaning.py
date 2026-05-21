from __future__ import annotations

import re

import pandas as pd

URL_PATTERN = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
MENTION_PATTERN = re.compile(r"@\w+")
WHITESPACE_PATTERN = re.compile(r"\s+")
NON_TEXT_PATTERN = re.compile(r"[^0-9A-Za-zÀ-ÖØ-öø-ÿĀ-ž\s]")


def clean_review_text(text: object) -> str:
    if text is None or pd.isna(text):
        return ""

    normalized = str(text).lower().strip()
    normalized = URL_PATTERN.sub(" ", normalized)
    normalized = MENTION_PATTERN.sub(" ", normalized)
    normalized = NON_TEXT_PATTERN.sub(" ", normalized)
    normalized = WHITESPACE_PATTERN.sub(" ", normalized)
    return normalized.strip()


def clean_reviews_dataframe(dataframe: pd.DataFrame) -> pd.DataFrame:
    cleaned = dataframe.copy()

    if "content" not in cleaned.columns:
        raise ValueError("Expected a content column in the review dataframe.")

    cleaned["content_clean"] = cleaned["content"].map(clean_review_text)
    cleaned["content_length"] = cleaned["content_clean"].str.len()
    cleaned = cleaned[cleaned["content_length"] > 0].copy()

    if "review_id" in cleaned.columns:
        cleaned = cleaned.drop_duplicates(subset=["review_id"], keep="first")
    else:
        cleaned = cleaned.drop_duplicates(subset=["content_clean"], keep="first")

    return cleaned.reset_index(drop=True)
