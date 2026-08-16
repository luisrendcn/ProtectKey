# Historias de usuario

| ID | Historia de usuario | Prioridad | Criterios de aceptacion |
| --- | --- | --- | --- |
| HU-01 | Como usuario del sistema, quiero cargar la informacion requerida para realizar un analisis, para iniciar el proceso de deteccion. | Alta | Permite ingresar o cargar informacion; verifica formato valido; informa errores; permite continuar cuando los datos son correctos. |
| HU-02 | Como usuario del sistema, quiero que la informacion ingresada sea validada antes del analisis, para evitar resultados generados a partir de datos incorrectos. | Alta | Valida campos requeridos; identifica datos incompletos o invalidos; informa el motivo; no ejecuta analisis con datos invalidos. |
| HU-03 | Como usuario del sistema, quiero que los datos sean procesados antes de ser analizados por el modelo, para garantizar que tengan las caracteristicas necesarias para realizar la clasificacion. | Alta | Recibe datos validados; aplica preprocesamiento definido; genera datos compatibles con el modelo; permite continuar al analisis. |
| HU-04 | Como usuario encargado del analisis, quiero que el modelo analice los datos suministrados, para identificar comportamientos asociados con los escenarios de ataque definidos. | Alta | El modelo recibe datos procesados; realiza el analisis; genera clasificacion; deja el resultado disponible. |
| HU-05 | Como usuario del sistema, quiero conocer si el comportamiento analizado corresponde a una condicion normal o potencialmente maliciosa, para interpretar el resultado de la deteccion. | Alta | Presenta clasificacion; diferencia casos normales y maliciosos; corresponde a la salida del modelo; permite interpretar la clasificacion. |
| HU-06 | Como usuario del sistema, quiero visualizar los resultados del analisis de manera clara, para comprender el comportamiento identificado por el modelo. | Alta | Muestra resultados organizados; presenta clasificacion; diferencia resultados normales y maliciosos; usa informacion comprensible. |
| HU-07 | Como usuario del sistema, quiero consultar los resultados de analisis realizados anteriormente, para comparar las pruebas y revisar el comportamiento del sistema. | Media | Almacena resultados definidos; permite consultar registros; conserva informacion necesaria; la consulta no modifica resultados. |
| HU-08 | Como integrante del equipo de desarrollo, quiero ejecutar diferentes escenarios de prueba sobre el modelo, para comprobar su comportamiento frente a los datos definidos en la investigacion. | Alta | Existen escenarios definidos; se puede ejecutar analisis; cada ejecucion genera resultado; los resultados sirven para evaluacion. |
| HU-09 | Como integrante del equipo de desarrollo, quiero obtener metricas de desempeno del modelo, para determinar su comportamiento en los escenarios evaluados. | Alta | Utiliza metricas establecidas; calcula metricas desde pruebas; permite comparar resultados; apoya la evaluacion. |
| HU-10 | Como integrante del equipo de desarrollo, quiero registrar los resultados de las pruebas realizadas, para conservar evidencia del proceso de evaluacion. | Media | Cada prueba queda asociada a su resultado; conserva informacion necesaria; permite consulta posterior; evita modificacion accidental. |
| HU-11 | Como integrante del equipo de desarrollo, quiero ejecutar las pruebas en un entorno controlado, para evitar afectar sistemas externos durante la investigacion. | Alta | Usa recursos autorizados; trabaja con escenarios definidos; no realiza pruebas externas sin autorizacion; documenta actividades. |
| HU-12 | Como integrante del equipo de desarrollo, quiero repetir una prueba bajo las mismas condiciones, para comprobar la consistencia de los resultados obtenidos. | Alta | Conserva condiciones necesarias; permite usar el mismo conjunto de datos; compara resultados; registra diferencias para analisis. |

## Prioridades

- Alta: HU-01, HU-02, HU-03, HU-04, HU-05, HU-06, HU-08, HU-09, HU-11 y HU-12.
- Media: HU-07 y HU-10.
