from __future__ import annotations

from datetime import datetime
from typing import Any

import pandas as pd

from .models import ReviewRecord

try:
    from google_play_scraper import Sort, reviews_all
except ImportError:  # pragma: no cover - handled gracefully at runtime
    Sort = None
    reviews_all = None


def _to_review_record(item: dict[str, Any]) -> ReviewRecord:
    return ReviewRecord(
        review_id=str(item.get("reviewId", "")),
        user_name=str(item.get("userName", "")),
        content=str(item.get("content", "")),
        score=int(item.get("score", 0) or 0),
        review_date=_parse_review_date(item.get("at")),
        thumbs_up_count=int(item.get("thumbsUpCount", 0) or 0),
        review_version=item.get("reviewCreatedVersion"),
    )


def _parse_review_date(value: Any) -> datetime | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value
    try:
        return pd.to_datetime(value).to_pydatetime()
    except Exception:
        return None


def scrape_reviews(
    app_id: str,
    language: str = "id",
    country: str = "id",
    max_reviews: int | None = 1000,
) -> pd.DataFrame:
    if reviews_all is None or Sort is None:
        raise RuntimeError(
            "google-play-scraper is not installed. Install the project requirements before running the scraper."
        )

    raw_reviews = reviews_all(
        app_id,
        lang=language,
        country=country,
        sort=Sort.MOST_RELEVANT,
    )

    if max_reviews is not None:
        raw_reviews = raw_reviews[:max_reviews]

    records = [_to_review_record(review) for review in raw_reviews]

    return pd.DataFrame(
        [
            {
                "review_id": record.review_id,
                "user_name": record.user_name,
                "content": record.content,
                "score": record.score,
                "review_date": record.review_date,
                "thumbs_up_count": record.thumbs_up_count,
                "review_version": record.review_version,
            }
            for record in records
        ]
    )
