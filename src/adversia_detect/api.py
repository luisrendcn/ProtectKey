from __future__ import annotations

from fastapi import FastAPI, HTTPException

from .config import load_settings
from .detector import BaselineAdversarialDetector
from .evaluation import calculate_metrics
from .repository import JsonlAnalysisRepository
from .schemas import AnalysisRequest, AnalysisResult, EvaluationMetrics, EvaluationRequest
from .validation import ValidationError

settings = load_settings()
detector = BaselineAdversarialDetector(attack_threshold=settings.attack_threshold)
repository = JsonlAnalysisRepository(settings.storage_path)

app = FastAPI(
    title="AdversIA Detect",
    description="API academica para detectar comportamientos asociados a ataques adversariales.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/analyses", response_model=AnalysisResult)
def create_analysis(payload: AnalysisRequest) -> AnalysisResult:
    try:
        result = detector.analyze(payload)
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    repository.save(result)
    return result


@app.get("/analyses", response_model=list[AnalysisResult])
def list_analyses() -> list[AnalysisResult]:
    return repository.list_all()


@app.post("/evaluate", response_model=EvaluationMetrics)
def evaluate_model(payload: EvaluationRequest) -> EvaluationMetrics:
    try:
        return calculate_metrics(payload.expected, payload.predicted)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
