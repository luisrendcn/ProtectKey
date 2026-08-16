from __future__ import annotations

from .schemas import Classification, EvaluationMetrics


def calculate_metrics(
    expected: list[Classification], predicted: list[Classification]
) -> EvaluationMetrics:
    if len(expected) != len(predicted):
        raise ValueError("expected y predicted deben tener la misma longitud")
    if not expected:
        raise ValueError("se requiere al menos una muestra para evaluar")

    positive = Classification.potentially_malicious
    true_positive = sum(1 for e, p in zip(expected, predicted, strict=True) if e == p == positive)
    true_negative = sum(1 for e, p in zip(expected, predicted, strict=True) if e == p != positive)
    false_positive = sum(1 for e, p in zip(expected, predicted, strict=True) if e != positive and p == positive)
    false_negative = sum(1 for e, p in zip(expected, predicted, strict=True) if e == positive and p != positive)

    accuracy = (true_positive + true_negative) / len(expected)
    precision = _safe_divide(true_positive, true_positive + false_positive)
    recall = _safe_divide(true_positive, true_positive + false_negative)
    f1_score = _safe_divide(2 * precision * recall, precision + recall)

    return EvaluationMetrics(
        accuracy=round(accuracy, 4),
        precision=round(precision, 4),
        recall=round(recall, 4),
        f1_score=round(f1_score, 4),
        total_samples=len(expected),
    )


def _safe_divide(numerator: float, denominator: float) -> float:
    return numerator / denominator if denominator else 0.0
