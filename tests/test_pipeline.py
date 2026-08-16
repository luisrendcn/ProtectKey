from __future__ import annotations

import unittest

from adversia_detect.detector import BaselineAdversarialDetector
from adversia_detect.evaluation import calculate_metrics
from adversia_detect.preprocessing import prepare_features
from adversia_detect.schemas import AnalysisRequest, Classification


class PipelineTests(unittest.TestCase):
    def test_prepare_features_normalizes_and_sorts_values(self) -> None:
        features = prepare_features({"z": 10, "a": 5})

        self.assertEqual(list(features), ["a", "z"])
        self.assertEqual(features["z"], 1.0)
        self.assertEqual(features["a"], 0.5)

    def test_detector_flags_suspicious_adversarial_signal(self) -> None:
        detector = BaselineAdversarialDetector(attack_threshold=0.6)
        result = detector.analyze(
            AnalysisRequest(
                sample_id="sample-1",
                features={
                    "confidence_drop": 0.9,
                    "input_perturbation": 0.8,
                    "prediction_entropy": 0.7,
                },
            )
        )

        self.assertEqual(result.classification, Classification.potentially_malicious)
        self.assertGreaterEqual(result.attack_score, 0.6)

    def test_detector_keeps_low_signal_as_normal(self) -> None:
        detector = BaselineAdversarialDetector(attack_threshold=0.8)
        result = detector.analyze(
            AnalysisRequest(
                sample_id="sample-2",
                features={
                    "average_latency": 0.1,
                    "request_volume": 0.2,
                    "benign_activity_ratio": 0.3,
                },
            )
        )

        self.assertEqual(result.classification, Classification.normal)

    def test_metrics_are_calculated(self) -> None:
        metrics = calculate_metrics(
            expected=[
                Classification.potentially_malicious,
                Classification.normal,
                Classification.potentially_malicious,
                Classification.normal,
            ],
            predicted=[
                Classification.potentially_malicious,
                Classification.normal,
                Classification.normal,
                Classification.normal,
            ],
        )

        self.assertEqual(metrics.total_samples, 4)
        self.assertEqual(metrics.accuracy, 0.75)
        self.assertEqual(metrics.precision, 1.0)
        self.assertEqual(metrics.recall, 0.5)
        self.assertEqual(metrics.f1_score, 0.6667)


if __name__ == "__main__":
    unittest.main()
