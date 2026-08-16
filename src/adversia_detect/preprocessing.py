from __future__ import annotations


def normalize_features(features: dict[str, float]) -> dict[str, float]:
    values = {name: float(value) for name, value in features.items()}
    if not values:
        return {}

    max_abs = max(abs(value) for value in values.values()) or 1.0
    return {name: round(value / max_abs, 6) for name, value in values.items()}


def prepare_features(features: dict[str, float]) -> dict[str, float]:
    normalized = normalize_features(features)
    return dict(sorted(normalized.items()))
