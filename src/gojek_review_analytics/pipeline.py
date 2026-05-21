from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from .cleaning import clean_reviews_dataframe
from .config import PipelineConfig, ensure_project_directories
from .scraper import scrape_reviews
from .sentiment import SentimentAnalyzer
from .storage import save_dataframe_csv, save_dataframe_parquet, save_json

DEFAULT_STOPWORDS = {
    "dan",
    "yang",
    "di",
    "ke",
    "dari",
    "ini",
    "itu",
    "aja",
    "saya",
    "aku",
    "kamu",
    "untuk",
    "the",
    "a",
    "an",
    "is",
    "to",
}


@dataclass(slots=True)
class PipelineResult:
    raw_reviews: pd.DataFrame
    clean_reviews: pd.DataFrame
    curated_reviews: pd.DataFrame
    insights: dict[str, object]


def _build_insights(dataframe: pd.DataFrame) -> dict[str, object]:
    total_reviews = int(len(dataframe))
    sentiment_counts = dataframe["sentiment"].value_counts(dropna=False).to_dict()
    average_rating = float(dataframe["score"].mean()) if total_reviews else 0.0

    review_dates = (
        pd.to_datetime(dataframe["review_date"], errors="coerce")
        if "review_date" in dataframe.columns
        else pd.Series(dtype="datetime64[ns]")
    )
    if not review_dates.empty:
        daily_volume = (
            pd.DataFrame({"review_date": review_dates})
            .dropna()
            .assign(review_day=lambda frame: frame["review_date"].dt.date)
            .groupby("review_day")
            .size()
            .reset_index(name="review_count")
            .sort_values("review_day")
        )
        daily_trend = daily_volume.to_dict(orient="records")
    else:
        daily_trend = []

    word_counter: Counter[str] = Counter()
    for text in dataframe.get("content_clean", pd.Series(dtype=str)).fillna(""):
        tokens = [
            token
            for token in str(text).split()
            if len(token) > 2 and token not in DEFAULT_STOPWORDS
        ]
        word_counter.update(tokens)

    return {
        "total_reviews": total_reviews,
        "average_rating": average_rating,
        "sentiment_counts": sentiment_counts,
        "daily_review_trend": daily_trend,
        "top_keywords": word_counter.most_common(20),
    }


class GojekReviewPipeline:
    def __init__(
        self,
        config: PipelineConfig | None = None,
        sentiment_analyzer: SentimentAnalyzer | None = None,
    ) -> None:
        self.config = config or PipelineConfig()
        self.sentiment_analyzer = sentiment_analyzer or SentimentAnalyzer(
            self.config.sentiment_model
        )

    def run(self) -> PipelineResult:
        ensure_project_directories()

        raw_reviews = scrape_reviews(
            app_id=self.config.app_id,
            language=self.config.language,
            country=self.config.country,
            max_reviews=self.config.max_reviews,
        )
        save_dataframe_csv(raw_reviews, Path(self.config.raw_reviews_path))

        clean_reviews = clean_reviews_dataframe(raw_reviews)
        save_dataframe_csv(clean_reviews, Path(self.config.clean_reviews_path))

        curated_reviews = self.sentiment_analyzer.analyze_dataframe(clean_reviews)
        save_dataframe_parquet(curated_reviews, Path(self.config.curated_reviews_path))

        insights = _build_insights(curated_reviews)
        save_json(insights, Path(self.config.insights_path))

        return PipelineResult(
            raw_reviews=raw_reviews,
            clean_reviews=clean_reviews,
            curated_reviews=curated_reviews,
            insights=insights,
        )
