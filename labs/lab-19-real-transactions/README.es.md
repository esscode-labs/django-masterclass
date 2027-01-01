# Lab 19: Movimientos de stock con el ORM real de Django

Capa de Django real para la lección 6 del curso 'Django a escala: arquitectura, consultas y tareas'. Unos 12 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. A diferencia de los labs 1 a 18, este lab ejecuta **Django real** (la versión fijada en `requirements.txt`) con una base SQLite en memoria y pytest-django en un proceso hijo.

## Tarea

Abre `services.py`. El punto de partida es la versión ingenua de cada función; su docstring lista las reglas.

1. `reserve(sku, qty)`: un solo `UPDATE` condicional con `filter(...).update(qty=F("qty") - qty)`. Sin `SELECT` antes.
2. `move_stock(src, dst, qty)`: los dos updates dentro de `transaction.atomic()`. Si falta una fila o el origen quedaría por debajo de cero (la tabla tiene una restricción `CHECK` real), no cambia nada y la función devuelve `False`.
3. `adjust_locked(sku, delta)`: `select_for_update()` dentro de `transaction.atomic()`, una comprobación y luego la escritura. Lanza `ValueError` si el resultado sería negativo.
4. `restock_all(delta)`: todas las filas, una sola sentencia.
5. Ejecuta `python -m checks lab-19`.

## Qué muestra este lab y qué no

SQLite ignora `select_for_update()`: no toma ningún bloqueo y nadie espera. Por eso la comprobación demuestra que tu código pide el bloqueo **dentro de un bloque atómico** (la misma condición que PostgreSQL exige con un error), no que dos peticiones se bloqueen entre sí. Para ver una espera de bloqueo real necesitas PostgreSQL y dos conexiones: la lección describe el ejercicio.

## Resultado esperado

La comprobación imprime `PASS lab-19`. Si falla, nombra la prueba y da una pista.

## Compruébalo tú

```
python -m checks lab-19
```

La respuesta de referencia está en `solutions/lab-19-real-transactions/`: ábrela cuando la comprobación pase. El proyecto que usan las pruebas está en `real/` (modelos, una migración real, ajustes). Revisa la documentación de tu versión de Django antes de fiarte de cualquier regla de aquí.
