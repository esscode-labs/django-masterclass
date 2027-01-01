# Laboratorio 4: Lee un plan de consulta y elige un índice

Lección 4 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-04/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `plan_tool.py` y lee las dos funciones. El laboratorio usa una base `sqlite3` en memoria porque no necesita servidor; PostgreSQL imprime los planes con otro formato, así que consulta su documentación.
2. Completa `plan_kind(conn, sql)`: ejecuta `EXPLAIN QUERY PLAN` y devuelve `index` cuando una línea del plan empieza por `SEARCH`, y `scan` en caso contrario.
3. Completa `pick_index(conn, sql, candidates)`: prueba cada candidato `(nombre, create_sql)`, devuelve el nombre del primero que convierte el plan en `index` y devuelve `None` si ninguno ayuda. Un experimento no debe dejar ningún índice.
4. Ejecuta `python -m checks lab-04`.

## Resultado esperado

La comprobación imprime `PASS lab-04`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-04
```

La solución de referencia está en `solutions/lab-04-query-plans/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
