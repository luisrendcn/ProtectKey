# AdversIA Detect

Prototipo academico para la deteccion de comportamientos adversariales en sistemas de Inteligencia Artificial Autonoma (IAA). El proyecto inicia con una API en FastAPI, un pipeline de validacion y preprocesamiento, un detector base reemplazable por modelos de aprendizaje automatico, registro local de resultados y calculo de metricas de evaluacion.

## Alcance inicial

- Cargar o ingresar datos para analisis de seguridad.
- Validar campos requeridos, tipos de dato y compatibilidad del formato.
- Preprocesar variables numericas para enviarlas al detector.
- Clasificar cada muestra como `normal` o `potencialmente_malicioso`.
- Registrar resultados para consulta y evaluacion posterior.
- Calcular metricas basicas: exactitud, precision, sensibilidad y F1.

## Estructura

```text
src/adversia_detect/
  api.py              API FastAPI y endpoints Swagger
  config.py           Configuracion por variables de entorno
  detector.py         Detector base y contrato del modelo
  evaluation.py       Metricas de desempeno
  preprocessing.py    Preparacion de datos
  repository.py       Registro JSONL de resultados
  schemas.py          Modelos de datos
  validation.py       Validacion de muestras
docs/
  documento_tecnico.md
  historias_usuario.md
  recursos_presupuesto.md
  requisitos.md
tests/
  test_pipeline.py
```

## Requisitos

- Python 3.11 o superior
- FastAPI
- Uvicorn
- Pydantic
- NumPy
- Scikit-learn

## Instalacion

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[dev]"
```

## Ejecucion

```bash
uvicorn adversia_detect.api:app --reload
```

Luego abre Swagger en:

```text
http://127.0.0.1:8000/docs
```

## Ejemplo de analisis

```bash
curl -X POST "http://127.0.0.1:8000/analyses" ^
  -H "Content-Type: application/json" ^
  -d "{\"sample_id\":\"prueba-001\",\"features\":{\"confidence_drop\":0.72,\"input_perturbation\":0.8,\"prediction_entropy\":0.67},\"metadata\":{\"scenario\":\"fgsm_controlado\"}}"
```

## Pruebas

```bash
python -m unittest discover -s tests
```

## Seguridad academica

Este prototipo esta pensado para pruebas controladas con datos y escenarios autorizados. No ejecuta acciones ofensivas contra sistemas externos y no debe usarse como solucion comercial de ciberseguridad.
