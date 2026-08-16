from __future__ import annotations

import json
from pathlib import Path

from .schemas import AnalysisResult


class JsonlAnalysisRepository:
    def __init__(self, path: Path) -> None:
        self.path = path

    def save(self, result: AnalysisResult) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as file:
            file.write(result.model_dump_json() + "\n")

    def list_all(self) -> list[AnalysisResult]:
        if not self.path.exists():
            return []

        results = []
        with self.path.open("r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    results.append(AnalysisResult.model_validate(json.loads(line)))
        return results
