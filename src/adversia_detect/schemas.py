from __future__ import annotations

from datetime import datetime, timezone
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


class Classification(StrEnum):
    normal = "normal"
    potentially_malicious = "potencialmente_malicioso"


class AnalysisRequest(BaseModel):
    sample_id: str = Field(default_factory=lambda: str(uuid4()))
    features: dict[str, float]
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("features")
    @classmethod
    def require_features(cls, value: dict[str, float]) -> dict[str, float]:
        if not value:
            raise ValueError("features debe incluir al menos una variable numerica")
        return value


class AnalysisResult(BaseModel):
    analysis_id: str = Field(default_factory=lambda: str(uuid4()))
    sample_id: str
    classification: Classification
    attack_score: float = Field(ge=0.0, le=1.0)
    explanation: list[str]
    processed_features: dict[str, float]
    metadata: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class EvaluationRequest(BaseModel):
    expected: list[Classification]
    predicted: list[Classification]

    @field_validator("predicted")
    @classmethod
    def match_lengths(cls, value: list[Classification], info: Any) -> list[Classification]:
        expected = info.data.get("expected")
        if expected is not None and len(value) != len(expected):
            raise ValueError("expected y predicted deben tener la misma longitud")
        return value


class EvaluationMetrics(BaseModel):
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    total_samples: int
