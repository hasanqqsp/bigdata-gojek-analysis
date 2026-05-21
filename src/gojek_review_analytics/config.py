from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CLEAN_DATA_DIR = DATA_DIR / "clean"
CURATED_DATA_DIR = DATA_DIR / "curated"
MODELS_DIR = PROJECT_ROOT / "models"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"


@dataclass(slots=True, frozen=True)
class PipelineConfig:
    app_id: str = "com.gojek.app"
    language: str = "id"
    country: str = "id"
    max_reviews: int | None = 1000
    sentiment_model: str = "w11wo/indonesian-roberta-base-sentiment-classifier"
    raw_reviews_path: Path = RAW_DATA_DIR / "gojek_reviews_raw.csv"
    clean_reviews_path: Path = CLEAN_DATA_DIR / "gojek_reviews_clean.csv"
    curated_reviews_path: Path = CURATED_DATA_DIR / "gojek_reviews_curated.parquet"
    insights_path: Path = CURATED_DATA_DIR / "gojek_insights.json"


def ensure_project_directories() -> None:
    for directory in [
        RAW_DATA_DIR,
        CLEAN_DATA_DIR,
        CURATED_DATA_DIR,
        MODELS_DIR,
        NOTEBOOKS_DIR,
        SCRIPTS_DIR,
    ]:
        directory.mkdir(parents=True, exist_ok=True)
