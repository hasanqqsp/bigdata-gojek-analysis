from __future__ import annotations

import argparse

from .config import PipelineConfig
from .pipeline import GojekReviewPipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the Gojek review analytics pipeline."
    )
    parser.add_argument(
        "--app-id", default="com.gojek.app", help="Google Play application id."
    )
    parser.add_argument("--language", default="id", help="Review language code.")
    parser.add_argument("--country", default="id", help="Review country code.")
    parser.add_argument(
        "--max-reviews",
        type=int,
        default=1000,
        help="Maximum number of reviews to collect.",
    )
    parser.add_argument(
        "--sentiment-model",
        default="w11wo/indonesian-roberta-base-sentiment-classifier",
        help="Transformers sentiment model name.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    config = PipelineConfig(
        app_id=args.app_id,
        language=args.language,
        country=args.country,
        max_reviews=args.max_reviews,
        sentiment_model=args.sentiment_model,
    )

    pipeline = GojekReviewPipeline(config=config)
    result = pipeline.run()

    print(f"Processed {len(result.curated_reviews)} reviews.")
    print(f"Raw output: {config.raw_reviews_path}")
    print(f"Clean output: {config.clean_reviews_path}")
    print(f"Curated output: {config.curated_reviews_path}")
    print(f"Insights output: {config.insights_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
