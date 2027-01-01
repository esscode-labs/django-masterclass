# Laboratorio 8: Procesa cada mensaje una vez y reintenta con espera progresiva

Lección 8 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-08/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `once.py`. La tabla `processed(key TEXT PRIMARY KEY)` recuerda los mensajes ya procesados.
2. Completa `handle_once(conn, key, work)`: dentro de un solo bloque `with conn:` inserta la clave y llama a `work(conn)`. Una clave repetida devuelve `duplicate` sin llamar a `work`; si `work` lanza un error, no se guarda nada (ni la clave ni el efecto) y el error se vuelve a lanzar; el éxito devuelve `done`.
3. Completa `backoff(attempt, base, cap)`: `min(cap, base * 2 ** attempt)` (sin aleatoriedad aquí, para que la comprobación sea exacta).
4. Ejecuta `python -m checks lab-08`.

## Resultado esperado

La comprobación imprime `PASS lab-08`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-08
```

La solución de referencia está en `solutions/lab-08-idempotency/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
