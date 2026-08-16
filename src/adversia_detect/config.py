from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    storage_path: Path = Path("storage/analyses.jsonl")
    model_path: Path | None = None
    attack_threshold: float = 0.65


def load_settings() -> Settings:
    model_path = os.getenv("ADVERSIA_MODEL_PATH") or None
    return Settings(
        storage_path=Path(os.getenv("ADVERSIA_STORAGE_PATH", "storage/analyses.jsonl")),
        model_path=Path(model_path) if model_path else None,
        attack_threshold=float(os.getenv("ADVERSIA_ATTACK_THRESHOLD", "0.65")),
    )
