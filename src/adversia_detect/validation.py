from __future__ import annotations

from math import isfinite

from .schemas import AnalysisRequest


class ValidationError(ValueError):
    pass


def validate_analysis_request(request: AnalysisRequest) -> None:
    if not request.sample_id.strip():
        raise ValidationError("sample_id no puede estar vacio")

    invalid = [
        name
        for name, value in request.features.items()
        if not isinstance(value, int | float) or not isfinite(float(value))
    ]
    if invalid:
        raise ValidationError(f"variables invalidas: {', '.join(sorted(invalid))}")
