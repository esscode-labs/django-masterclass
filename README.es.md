# Django Masterclass: construye apps listas para producción: playground

Para usar con el curso. Datos sintéticos, empresa y app ficticias (Kestrel Dispatch, un servicio de despacho de paquetes; el dominio es `dispatch.example.test`).

Repositorio de práctica del curso avanzado de Django: capas y límites, rendimiento de consultas, trabajo en segundo plano en el que puedes confiar, diseño de APIs, y endurecimiento y operación. Cada laboratorio se ejecuta **sin conexión** solo con la biblioteca estándar de Python: sin red, sin servidor, sin clave, y **Django, Django REST framework y Celery no están instalados**. Cada laboratorio es un pequeño verificador o una pequeña simulación que escribes tú: lee el texto de un archivo del proyecto con el módulo estándar `ast`, o corre contra una base `sqlite3` en memoria o una función diminuta, e informa de lo que es inseguro o lento. SQLite aparece solo en los laboratorios sin conexión: la app del curso apunta a PostgreSQL, cuyos planes de consulta y bloqueos se comportan distinto en los detalles. pytest se usa solo para las pruebas de este repositorio.

Las reglas que usan las comprobaciones (por ejemplo: una vista nunca toca `.objects`, una tarea se pone en cola después del commit, un webhook se verifica con una comparación de tiempo constante) son **reglas del curso** para que puedas probar tu código. Revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en cualquiera de ellas.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Haz clic en "Use this template" y luego en "Open in a codespace".
2. Espera a que se construya el contenedor (instala pytest por sí solo).
3. En la terminal ejecuta `python -m checks all`. Deberías ver 18 líneas que empiezan por FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**Local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt`.
3. Ejecuta `python -m checks all`.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por laboratorio con un README (inglés y español) y el archivo inicial. Los comandos se ejecutan desde esta carpeta raíz.
- `data/fixtures/dj/lab-NN/`: los escenarios que usan las comprobaciones; las respuestas esperadas están al lado.
- `solutions/`: las soluciones de referencia. Ábrelas solo después de intentarlo.
- `checks/`: `python -m checks lab-03` imprime PASS o FAIL con una pista. `python -m checks all` comprueba todos los laboratorios. `--solutions` comprueba las soluciones de referencia.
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
| 18 | 16 | `labs/lab-18-capstone-score/` | nada: califica los laboratorios 16 y 17 |

Las lecciones 1 a 15 coinciden con los laboratorios 1 a 15. La lección 16 es el proyecto final: dos puntos de control (laboratorios 16 y 17) y la calificación (laboratorio 18, tres notas sobre 100; la meta es 100, 100, 100).

## Para los autores del curso

Los archivos compartidos se copian, nunca se importan entre carpetas: `harness/`, `checks/__init__.py`, `__main__.py`, `run.py`, `lib.py`, `pytest.ini`, `requirements.txt`, el archivo de exclusión, `templates/evidence.md` y los dos ayudantes de prueba pequeños son idénticos byte a byte a los del playground `django-first-app-safely` (`tests/test_shared_and_data.py` los vigila). `checks/vlib.py`, `checks/capstone.py`, `checks/labs.py` y `checks/lab_NN.py` son propios de este curso.

## Solución de problemas

- `No module named checks`: ejecuta los comandos desde la carpeta raíz del playground (la que tiene este README).
- Una comprobación dice que falta un archivo: estás en la carpeta equivocada o borraste un archivo inicial. Restáuralo desde el repositorio.
- El laboratorio 18 informa de hallazgos: pertenecen a los laboratorios 16 y 17; corrígelos allí.
