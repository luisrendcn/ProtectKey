from __future__ import annotations

from adversia_detect.detector import BaselineAdversarialDetector
from adversia_detect.schemas import AnalysisRequest


def main() -> None:
    detector = BaselineAdversarialDetector()
    request = AnalysisRequest(
        sample_id="escenario-controlado-001",
        features={
            "confidence_drop": 0.72,
            "input_perturbation": 0.8,
            "prediction_entropy": 0.67,
            "benign_activity_ratio": 0.2,
        },
        metadata={"scenario": "prueba_controlada"},
    )
    result = detector.analyze(request)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
