# ProtecKey

### Prototipo web para clasificar tráfico de red potencialmente malicioso

ProtecKey es un proyecto de grado que integra análisis de tráfico de red, aprendizaje automático y una interfaz web para apoyar la revisión de eventos de seguridad. Su modelo LightGBM clasifica registros como normales o potencialmente maliciosos y permite explorar resultados individuales, por lotes y en monitoreo local.

La investigación estudia la clasificación de tráfico como punto de partida para analizar sistemas de detección de intrusos. El prototipo actual usa aprendizaje supervisado; el estudio de evasión mediante aprendizaje por refuerzo forma parte del trabajo futuro.

<p align="center">
  <a href="https://luisrendcn-proteckey-demo.onrender.com/">
    <img src="https://api.qrserver.com/v1/create-qr-code/?size=180x180&data=https%3A%2F%2Fluisrendcn-proteckey-demo.onrender.com%2F" width="150" alt="Código QR para abrir el laboratorio interactivo de ProtecKey">
  </a><br>
  <a href="https://luisrendcn-proteckey-demo.onrender.com/">Abrir demo interactiva</a>
</p>

## El problema

El análisis manual de muchos registros de red dificulta priorizar conexiones que merecen revisión. ProtecKey procesa las características de cada flujo con un clasificador LightGBM y presenta señales que ayudan a explorar los datos, evaluar el modelo y consultar los resultados.

La predicción es una clasificación del modelo: no confirma por sí sola un ataque ni reemplaza la revisión del contexto.

## Demo

El laboratorio interactivo permite mover el umbral de decisión y observar cómo cambian la precisión, la sensibilidad, F1, la tasa de falsas alarmas y la matriz de confusión. Los resultados se calcularon con el artefacto `modelo_proteckey_lightgbm.joblib` y las 82.332 filas del conjunto **UNSW-NB15 testing set**. La página sirve los resultados precomputados; no recibe tráfico de visitantes, archivos ni conexiones de red.

La salida `predict_proba` se usa como puntuación del modelo para aplicar el umbral. Esa puntuación no está calibrada como probabilidad de ataque. La evaluación describe el conjunto de prueba utilizado y no anticipa el desempeño en otra red.

## Artículo de investigación

El artículo presenta el diseño, desarrollo y evaluación del prototipo:

**[Prototipo web para clasificar tráfico de red potencialmente malicioso mediante aprendizaje automático](docs/paper/articulo-proteckey.pdf)** · [Ver en línea](https://github.com/luisrendcn/ProtectKey/blob/main/docs/paper/articulo-proteckey.pdf)

## Capturas

### Panel de monitoreo activo

![Panel de monitoreo activo de ProtecKey](docs/assets/monitor-activo.png)

### Panel de monitoreo detenido

![Panel de monitoreo detenido de ProtecKey](docs/assets/monitor-detenido.png)

## Funcionalidades

- Análisis individual mediante formulario o archivo CSV.
- Procesamiento de registros por lotes.
- Clasificación en normal y potencialmente malicioso.
- Evaluación de predicciones cuando hay etiquetas reales: TP, TN, FP y FN.
- Historial de análisis individuales y por lotes en PostgreSQL.
- Panel SOC con resultados, eventos y exploración de registros.
- Monitoreo local de flujos de red con visualización en tiempo real.
- Controles de acceso para las funciones de monitoreo.
- Laboratorio educativo sobre clasificación y evaluación de IDS.

## Tecnologías

| Área | Tecnologías |
|---|---|
| Interfaz | React, Vite, JavaScript, CSS |
| API y servicios | Python, FastAPI |
| Clasificación | LightGBM, scikit-learn, Pandas |
| Persistencia | PostgreSQL |
| Entorno | Docker, Docker Compose |
| Datos de evaluación | UNSW-NB15 |

## Arquitectura

```text
Navegador React
      │
      ▼
API Gateway ─────── Detection Service ─── LightGBM
      │
      ├──────────── Data Service ───────── PostgreSQL
      └──────────── Evaluation Service

Sensor local de red ─── eventos de monitoreo ─── Interfaz SOC
```

Los servicios separan la entrada de solicitudes, validación, detección, evaluación y almacenamiento. El sensor de red se ejecuta en el equipo configurado para el monitoreo.

## Ejecutar localmente

Se requiere Docker Desktop con Docker Compose y Git.

1. Clona el repositorio y entra al directorio:

   ```bash
   git clone https://github.com/luisrendcn/ProtectKey.git
   cd ProtectKey
   ```

2. Crea un archivo `.env` a partir de `.env.example` y configura las variables solicitadas, en especial las contraseñas y tokens.

3. Inicia los servicios:

   ```bash
   docker compose up --build
   ```

4. Abre la aplicación en [http://localhost:5173](http://localhost:5173).

El monitor local puede requerir permisos de captura y configuración propios del sistema operativo. Las opciones de análisis y consulta se pueden explorar por separado desde la aplicación.

## Evaluación del modelo

El script `scripts/build_demo_metrics.py` reproduce los datos que utiliza el laboratorio. Con Python y las versiones fijadas en `requirements.txt`:

```bash
python -m pip install -r requirements.txt
python scripts/build_demo_metrics.py
```

Con el umbral predeterminado de 0,50 para `modelo_proteckey_lightgbm.joblib`, la evaluación del conjunto de prueba arroja:

| Métrica | Resultado |
|---|---:|
| Registros | 82.332 |
| Exactitud | 90,50 % |
| Precisión | 87,19 % |
| Sensibilidad | 97,01 % |
| F1 | 91,84 % |

El control de umbral de la demo vuelve a calcular las métricas a partir de puntuaciones de este mismo artefacto. El artículo también reporta resultados de un modelo reentrenado; esas cifras corresponden a ese experimento y deben leerse por separado.

## Estructura del repositorio

```text
ProtectKey/
├── data/                         # Conjunto de prueba UNSW-NB15
├── docs/
│   ├── assets/                   # Capturas de la aplicación
│   └── paper/                    # Artículo de investigación
├── frontend/                     # Interfaz React y laboratorio público
│   └── public/demo/              # Resultados estáticos de evaluación
├── models/                       # Modelos serializados
├── scripts/                      # Utilidades reproducibles
├── secure-access/                # Componentes de acceso al monitor
├── services/                     # API Gateway y microservicios
├── tests/                        # Pruebas del proyecto
├── docker-compose.yml
└── README.md
```

## Autores

- **Luis Fernando Rendón López**
- **Alejandro Giraldo Patiño**

Trabajo de grado en Ingeniería de Sistemas. El artículo reconoce la dirección académica de Juan Carlos Briñez de León.
