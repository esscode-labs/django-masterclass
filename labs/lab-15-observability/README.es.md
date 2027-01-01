# Laboratorio 15: Limpia registros y decide cuándo alertar

Lección 15 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-15/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `obs.py` y lee las tres funciones.
2. Completa `scrub(record)`: devuelve una copia donde cada valor cuya clave contiene `password`, `token`, `secret`, `authorization`, `cookie` o `api_key` (en cualquier caso) se reemplaza por `[redacted]`, también dentro de diccionarios y listas anidados.
3. Completa `percentile(values, q)` (rango más cercano) y `should_alert(latencies, limit, min_samples)`.
4. Ejecuta `python -m checks lab-15`.

## Resultado esperado

La comprobación imprime `PASS lab-15`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-15
```

La solución de referencia está en `solutions/lab-15-observability/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
