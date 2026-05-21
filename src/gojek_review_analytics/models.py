from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class ReviewRecord:
    review_id: str
    user_name: str
    content: str
    score: int
    review_date: datetime | None
    thumbs_up_count: int = 0
    review_version: str | None = None
