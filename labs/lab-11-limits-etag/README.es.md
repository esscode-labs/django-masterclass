# Laboratorio 11: Limita con un token bucket y responde con un ETag

Lección 11 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-11/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `limits.py` y lee las tres funciones.
2. Completa `allow(bucket, now, rate, burst)`: rellena los tokens por el tiempo transcurrido (nunca por encima de `burst`), gasta un token cuando hay al menos 1 y devuelve `(allowed, new_bucket)`.
3. Completa `etag_for(body)` (un prefijo de 16 caracteres del hex SHA-256 de los bytes, entre comillas) y `conditional_status(if_none_match, body)` (304 cuando la cabecera nombra el ETag actual; cuenta el prefijo débil `W/` y la forma de lista; `*` coincide con todo; si no, 200).
4. Ejecuta `python -m checks lab-11`.

## Resultado esperado

La comprobación imprime `PASS lab-11`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-11
```

La solución de referencia está en `solutions/lab-11-limits-etag/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
