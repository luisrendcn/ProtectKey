# Requisitos del sistema

Responsables: Alejandro / Luis

Objetivo: identificar, organizar y documentar las necesidades funcionales y tecnicas que debe cumplir la solucion propuesta para abordar el problema de ciberseguridad relacionado con sistemas de Inteligencia Artificial Autonoma (IAA).

## Requisitos funcionales

| ID | Requisito | Prioridad |
| --- | --- | --- |
| RF-01 | El sistema debera permitir al usuario ingresar o cargar los datos necesarios para realizar el analisis de seguridad del modelo de IAA. | Alta |
| RF-02 | El sistema debera validar los datos de entrada antes de iniciar el proceso de analisis, identificando informacion incompleta, invalida o incompatible con el formato establecido. | Alta |
| RF-03 | El sistema debera procesar los datos de entrada mediante el modelo de aprendizaje automatico definido para la deteccion de comportamientos asociados a ataques adversariales. | Alta |
| RF-04 | El sistema debera clasificar los datos analizados de acuerdo con las categorias de ataque contempladas en el alcance del proyecto. | Alta |
| RF-05 | El sistema debera indicar si los datos analizados presentan caracteristicas asociadas a un posible ataque adversarial o a un comportamiento normal. | Alta |
| RF-06 | El sistema debera presentar los resultados del analisis de manera comprensible, permitiendo diferenciar los casos detectados como potencialmente maliciosos de los casos normales. | Alta |
| RF-07 | El sistema debera proporcionar informacion que permita interpretar el resultado de la deteccion, de acuerdo con las variables utilizadas por el modelo. | Media |
| RF-08 | El sistema debera registrar los resultados de los analisis realizados para facilitar su consulta durante las pruebas y evaluacion del prototipo. | Media |
| RF-09 | El sistema debera permitir ejecutar diferentes pruebas sobre el modelo de deteccion utilizando los conjuntos de datos definidos para el proyecto. | Alta |
| RF-10 | El sistema debera generar informacion que permita evaluar el desempeno del modelo de deteccion, utilizando las metricas definidas durante la etapa de pruebas. | Alta |

## Requisitos no funcionales

| ID | Requisito | Prioridad |
| --- | --- | --- |
| RNF-01 | El sistema debera mantener la integridad de los datos utilizados durante el proceso de analisis y evaluacion. | Alta |
| RNF-02 | El sistema debera proporcionar los resultados de manera clara y comprensible, evitando presentar informacion innecesaria al usuario. | Media |
| RNF-03 | El sistema debera contar con un tiempo de respuesta adecuado para el procesamiento de las pruebas realizadas durante el proyecto. | Media |
| RNF-04 | El sistema debera permitir ejecutar las pruebas en un entorno controlado, evitando afectar sistemas externos o recursos que no hagan parte del proyecto. | Alta |
| RNF-05 | El sistema debera mantener la confidencialidad de la informacion utilizada durante las pruebas y evitar la exposicion de datos que no sean necesarios para el analisis. | Alta |
| RNF-06 | El sistema debera ser modular, permitiendo modificar o actualizar el modelo de aprendizaje automatico sin tener que reconstruir completamente la solucion. | Media |
| RNF-07 | El sistema debera permitir la reproduccion de las pruebas, utilizando las mismas condiciones y conjuntos de datos definidos para la evaluacion. | Alta |
| RNF-08 | El sistema debera poder ejecutarse en el hardware disponible para el desarrollo del proyecto, considerando sus capacidades de procesamiento y memoria. | Alta |
| RNF-09 | El sistema debera contar con documentacion suficiente para facilitar su instalacion, configuracion y ejecucion durante las pruebas. | Media |

## Requisitos tecnicos

| ID | Requisito | Prioridad |
| --- | --- | --- |
| RT-01 | El desarrollo del sistema se realizara utilizando Python como lenguaje principal de programacion. | Alta |
| RT-02 | El sistema debera utilizar herramientas de aprendizaje automatico y aprendizaje profundo compatibles con el proyecto, principalmente Scikit-learn y TensorFlow/Keras. | Alta |
| RT-03 | El procesamiento y preparacion de los datos debera apoyarse en herramientas como Pandas y NumPy. | Alta |
| RT-04 | El sistema debera disponer de una interfaz de comunicacion para sus funcionalidades mediante FastAPI. | Alta |
| RT-05 | Los resultados y la informacion que requieran persistencia deberan almacenarse mediante una base de datos PostgreSQL, cuando corresponda al alcance definido. | Media |
| RT-06 | La interaccion con la base de datos debera gestionarse mediante una herramienta de acceso compatible con Python, como SQLAlchemy. | Media |
| RT-07 | El proyecto debera utilizar Git y GitHub para el control de versiones y organizacion del codigo fuente. | Alta |
| RT-08 | El entorno de desarrollo debera permitir ejecutar pruebas controladas del modelo y del sistema utilizando los recursos de hardware disponibles. | Alta |
| RT-09 | Las pruebas de los servicios de la aplicacion podran realizarse mediante Swagger, verificando el funcionamiento de los servicios definidos. | Media |
| RT-10 | El proyecto podra utilizar Docker para facilitar la configuracion y reproduccion del entorno de ejecucion del prototipo. | Media |

## Restricciones

| ID | Restriccion |
| --- | --- |
| R-01 | El proyecto sera desarrollado por dos integrantes durante el periodo academico establecido para Trabajo de Grado 2. |
| R-02 | Las pruebas de deteccion se realizaran sobre los datos y escenarios definidos para el proyecto y en ambientes controlados. |
| R-03 | La solucion dependera de la capacidad de procesamiento del hardware disponible para los integrantes. |
| R-04 | El modelo de aprendizaje automatico sera evaluado con las metricas establecidas en la etapa de pruebas y no se asumira una efectividad absoluta frente a todos los ataques existentes. |
| R-05 | Las herramientas utilizadas deberan ser principalmente de codigo abierto o contar con una modalidad de uso que permita su utilizacion dentro del proyecto academico. |
