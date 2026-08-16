from __future__ import annotations

from dataclasses import dataclass

from .schemas import AnalysisRequest, AnalysisResult, Classification
from .preprocessing import prepare_features
from .validation import validate_analysis_request


SUSPICIOUS_FEATURE_HINTS = (
    "adversarial",
    "attack",
    "ataque",
    "perturbation",
    "perturbacion",
    "entropy",
    "entropia",
    "confidence_drop",
    "gradient",
)


@dataclass(frozen=True)
class DetectionDecision:
    score: float
    classification: Classification
    explanation: list[str]


class BaselineAdversarialDetector:
    def __init__(self, attack_threshold: float = 0.65) -> None:
        if not 0 < attack_threshold < 1:
            raise ValueError("attack_threshold debe estar entre 0 y 1")
        self.attack_threshold = attack_threshold

    def analyze(self, request: AnalysisRequest) -> AnalysisResult:
        validate_analysis_request(request)
        processed = prepare_features(request.features)
        decision = self._decide(processed)
        return AnalysisResult(
            sample_id=request.sample_id,
            classification=decision.classification,
            attack_score=decision.score,
            explanation=decision.explanation,
            processed_features=processed,
            metadata=request.metadata,
        )

    def _decide(self, processed_features: dict[str, float]) -> DetectionDecision:
        suspicious_values = [
            abs(value)
            for name, value in processed_features.items()
            if any(hint in name.lower() for hint in SUSPICIOUS_FEATURE_HINTS)
        ]
        all_values = [abs(value) for value in processed_features.values()]
        suspicious_signal = sum(suspicious_values) / len(suspicious_values) if suspicious_values else 0
        global_signal = sum(all_values) / len(all_values) if all_values else 0
        score = round(min(1.0, (0.7 * suspicious_signal) + (0.3 * global_signal)), 4)

        classification = (
            Classification.potentially_malicious
            if score >= self.attack_threshold
            else Classification.normal
        )
        explanation = [
            f"puntaje calculado: {score}",
            f"umbral de ataque: {self.attack_threshold}",
        ]
        if suspicious_values:
            explanation.append("se detectaron variables asociadas a patrones adversariales")
        else:
            explanation.append("no se encontraron nombres de variables asociados a ataque")

        return DetectionDecision(score=score, classification=classification, explanation=explanation)
