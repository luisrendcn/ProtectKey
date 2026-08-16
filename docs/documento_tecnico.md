# Documento tecnico

## 1. Objetivo

Definir la estructura tecnica de la solucion propuesta para la deteccion de comportamientos asociados a ataques adversariales en sistemas de Inteligencia Artificial Autonoma (IAA), estableciendo sus componentes principales, tecnologias, flujo de informacion, almacenamiento y condiciones necesarias para su desarrollo y evaluacion.

## 2. Alcance tecnico

El proyecto contempla el desarrollo de un prototipo academico de deteccion, capaz de recibir informacion de entrada, procesarla mediante tecnicas de aprendizaje automatico, identificar patrones asociados con los escenarios de ataque definidos y presentar los resultados obtenidos para su posterior evaluacion.

El sistema estara orientado a un entorno controlado de pruebas y no pretende sustituir soluciones comerciales de ciberseguridad ni garantizar la deteccion de la totalidad de amenazas existentes.

## 3. Arquitectura general

| Componente | Funcion |
| --- | --- |
| Interfaz / Cliente | Permitir al usuario interactuar con el sistema y consultar los resultados del analisis. |
| API | Recibir las solicitudes, validar la informacion y coordinar el procesamiento. |
| Modulo de procesamiento | Preparar y transformar los datos antes de enviarlos al modelo. |
| Modelo de IA/ML | Analizar los datos y realizar la clasificacion definida para el proyecto. |
| Base de datos | Almacenar la informacion que requiera persistencia, como resultados de analisis y registros de pruebas. |
| Modulo de evaluacion | Calcular las metricas necesarias para determinar el desempeno del modelo. |

## 4. Flujo general

```text
Entrada de datos -> Validacion -> Preprocesamiento -> Modelo de ML -> Clasificacion -> Resultado -> Registro -> Evaluacion
```

## 5. Tecnologias propuestas

| Tecnologia | Uso dentro del proyecto |
| --- | --- |
| Python | Lenguaje principal de desarrollo. |
| FastAPI | Desarrollo de los servicios de comunicacion de la aplicacion. |
| Scikit-learn | Desarrollo y evaluacion de modelos de aprendizaje automatico. |
| TensorFlow/Keras | Desarrollo de modelos de aprendizaje profundo, si el modelo seleccionado lo requiere. |
| Pandas | Manipulacion y preparacion de los datos. |
| NumPy | Operaciones numericas y procesamiento de datos. |
| PostgreSQL | Almacenamiento de informacion persistente, cuando sea necesario. |
| SQLAlchemy | Comunicacion entre la aplicacion y la base de datos. |
| Git/GitHub | Control de versiones y organizacion del desarrollo. |
| Docker | Configuracion y reproduccion del entorno de ejecucion, si resulta necesario. |
| Swagger | Pruebas de los servicios de la aplicacion. |

## 6. Requisitos tecnicos relacionados

- Ejecucion sobre el hardware disponible.
- Procesamiento controlado de los datos.
- Integracion con el modelo de aprendizaje automatico.
- Registro de resultados.
- Posibilidad de repetir las pruebas.
- Separacion entre los componentes del sistema.
- Control de versiones.
- Documentacion del proceso de instalacion y ejecucion.

## 7. Seguridad del prototipo

Las pruebas deberan realizarse exclusivamente sobre datos, modelos y ambientes controlados definidos para la investigacion. El prototipo no debera ejecutar acciones ofensivas sobre sistemas externos. Su proposito sera analizar y evaluar los escenarios definidos dentro del alcance academico.
