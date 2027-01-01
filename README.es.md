# Django a escala: arquitectura, consultas y tareas: playground

Para usar con el curso. Datos sintéticos, empresa y app ficticias (Rookhill Dispatch, un servicio de despacho de paquetes; el dominio es `dispatch.example.test`).

Repositorio de práctica del curso avanzado de Django: capas y límites, rendimiento de consultas, trabajo en segundo plano en el que puedes confiar, diseño de APIs, y endurecimiento y operación. Tiene **dos capas**, y este README dice con claridad cuál es cuál.

**Capa 1: verificadores y simulaciones sin conexión (labs 1 a 18).** Usan solo la biblioteca estándar de Python: sin red, sin servidor, sin clave, y no hacen falta Django, Django REST framework ni Celery. Cada lab es un pequeño verificador o simulación que escribes tú: lee el texto de un archivo del proyecto con el módulo estándar `ast`, o corre contra una base `sqlite3` en memoria o una función diminuta. Un verificador comprueba la forma del código contra una regla del curso, así que un patrón legal que la regla no reconoce puede aprobar; la lección lo dice donde importa.

**Capa 2: Django real (labs 19 a 24).** Estos labs instalan y ejecutan **Django 5.2, Django REST framework, Celery y pytest-django** en las versiones fijadas en `requirements.txt`. Tu código corre contra un ORM real, migraciones reales, transacciones reales, una tarea real de Celery en modo eager, un viewset real de DRF a través de su cliente de pruebas y la API de caché real de Django. La base es SQLite en memoria y la caché es memoria local, así que la capa es honesta con sus límites: SQLite ignora `select_for_update()` (ni bloqueo ni espera), el modo eager de Celery no tiene broker y no puede perder un mensaje, y un solo proceso no puede competir consigo mismo. El README de cada lab real lista lo que no muestra; la app del curso apunta a PostgreSQL, cuyos planes y bloqueos son distintos.

Las reglas que usan las comprobaciones (por ejemplo: una vista nunca toca `.objects`, una tarea se pone en cola después del commit, un webhook se verifica con una comparación de tiempo constante) son **reglas del curso** para que puedas probar tu código. Revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en cualquiera de ellas.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Haz clic en "Use this template" y luego en "Open in a codespace".
2. Espera a que se construya el contenedor (instala por sí solo los requisitos fijados).
3. En la terminal ejecuta `python -m checks all`. Deberías ver 24 líneas que empiezan por FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**Local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt` (instala Django, DRF, Celery y pytest-django; los labs 1 a 18 corren sin ellos, los labs 19 a 24 los necesitan).
3. Ejecuta `python -m checks all`.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por laboratorio con un README (inglés y español) y el archivo inicial. Los comandos se ejecutan desde esta carpeta raíz.
- `data/fixtures/dj/lab-NN/`: los escenarios que usan las comprobaciones de la capa 1; las respuestas esperadas están al lado.
- `real/`: el pequeño proyecto Django contra el que corren los labs reales (`realproj/` ajustes, `dispatch/` modelos y una migración real, `tests/` las pruebas de comportamiento). No lo editas; tus archivos se quedan en `labs/`.
- `solutions/`: las soluciones de referencia. Ábrelas solo después de intentarlo.
- `checks/`: `python -m checks lab-03` imprime PASS o FAIL con una pista. `python -m checks all` comprueba todos los laboratorios. `--solutions` comprueba las soluciones de referencia. `checks/real.py` ejecuta las pruebas reales en un proceso hijo.
- `tests/`: `pytest -q` prueba el propio repositorio: los archivos iniciales fallan con una pista, las soluciones pasan y los archivos compartidos son idénticos byte a byte a los del playground hermano `django-first-app-safely`.

## Laboratorios

| Lab | Lección | Carpeta | Tú escribes |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-layers/` | `layer_scan.py` |
| 02 | 2 | `labs/lab-02-services-selectors/` | `service_audit.py` |
| 03 | 3 | `labs/lab-03-feature-flags/` | `flag_lint.py` |
| 04 | 4 | `labs/lab-04-query-plans/` | `plan_tool.py` |
| 05 | 5 | `labs/lab-05-n-plus-one/` | `orders_query.py` |
| 06 | 6 | `labs/lab-06-transactions/` | `stock.py` |
| 07 | 7 | `labs/lab-07-task-scan/` | `task_scan.py` |
| 08 | 8 | `labs/lab-08-idempotency/` | `once.py` |
| 09 | 9 | `labs/lab-09-scheduled-jobs/` | `schedule.py` |
| 10 | 10 | `labs/lab-10-drf-scan/` | `drf_scan.py` |
| 11 | 11 | `labs/lab-11-limits-etag/` | `limits.py` |
| 12 | 12 | `labs/lab-12-webhook-verify/` | `webhook.py` |
| 13 | 13 | `labs/lab-13-test-review/` | `test_review.py` |
| 14 | 14 | `labs/lab-14-risk-map/` | `risk_map.py` |
| 15 | 15 | `labs/lab-15-observability/` | `obs.py` |
| 16 | 16 | `labs/lab-16-capstone-cp1/` | `selectors.py`, `services.py`, `views.py` |
| 17 | 16 | `labs/lab-17-capstone-cp2/` | `tasks.py`, `api.py`, `webhooks.py`, `logs.py` |
| 18 | 16 | `labs/lab-18-capstone-score/` | nada: califica los laboratorios 16 y 17 (forma del código) |
| 19 | 6 | `labs/lab-19-real-transactions/` | `services.py` (ORM real, atomic, F, select_for_update) |
| 20 | 5 | `labs/lab-20-real-query-budget/` | `feed.py` (presupuesto de consultas real) |
| 21 | 7, 8 | `labs/lab-21-real-celery-eager/` | `tasks.py` (tarea real de Celery, reintentos, idempotencia) |
| 22 | 10, 11 | `labs/lab-22-real-drf-scoping/` | `api.py` (viewset real de DRF) |
| 23 | 16 | `labs/lab-23-real-score/` | nada: califica los labs 19 a 22 y 24 (comportamiento) |
| 24 | 17 | `labs/lab-24-real-caching/` | `cache_layer.py` (API de caché real, guardia contra la estampida) |

Las lecciones 1 a 15 coinciden con los laboratorios 1 a 15. La lección 16 es el proyecto final: dos puntos de control (laboratorios 16 y 17) y dos calificaciones: el lab 18 lee la forma del código (tres notas sobre 100) y el lab 23 ejecuta tus labs reales (tres notas sobre 100). La meta es 100, 100, 100 en ambas. La lección 17 (caché) tiene el lab 24; va en la sección 2, después de la lección 6.

## Para los autores del curso

Los archivos compartidos se copian, nunca se importan entre carpetas: `harness/`, `checks/__init__.py`, `__main__.py`, `run.py`, `lib.py`, `pytest.ini`, el archivo de exclusión, `templates/evidence.md` y los dos ayudantes de prueba pequeños son idénticos byte a byte a los del playground `django-first-app-safely` (`tests/test_shared_and_data.py` los vigila). `requirements.txt` ya no es compartido: fija Django, DRF, Celery y pytest-django para la capa real. `checks/vlib.py`, `checks/capstone.py`, `checks/real.py`, `checks/labs.py` y `checks/lab_NN.py` son propios de este curso.

## Solución de problemas

- `No module named checks`: ejecuta los comandos desde la carpeta raíz del playground (la que tiene este README).
- Un lab real dice que faltan paquetes: ejecuta `pip install -r requirements.txt` dentro de tu entorno virtual.
- Una comprobación dice que falta un archivo: estás en la carpeta equivocada o borraste un archivo inicial. Restáuralo desde el repositorio.
- El laboratorio 18 informa de hallazgos: pertenecen a los laboratorios 16 y 17. El laboratorio 23 informa de pruebas que fallan: pertenecen a los labs 19 a 22 y 24.
