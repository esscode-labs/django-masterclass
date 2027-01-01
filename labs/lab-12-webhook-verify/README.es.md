# Laboratorio 12: Verifica un webhook firmado

Lección 12 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-12/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `webhook.py`. El secreto falso de los fixtures no es una clave real.
2. Completa `sign(secret, timestamp, body)`: HMAC-SHA256 de `timestamp + "." + body`, en hexadecimal.
3. Completa `verify(secret, header, body, now, tolerance)`: la cabecera tiene la forma `t=<número>,v1=<hex>`. Devuelve una lista ordenada de códigos: `BAD_HEADER`, `STALE`, `BAD_SIGNATURE`; una lista vacía significa válido. Compara con `hmac.compare_digest`.
4. Ejecuta `python -m checks lab-12`.

## Resultado esperado

La comprobación imprime `PASS lab-12`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-12
```

La solución de referencia está en `solutions/lab-12-webhook-verify/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
