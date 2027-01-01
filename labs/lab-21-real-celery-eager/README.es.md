# Lab 21: Una tarea real de Celery en modo eager

Capa de Django real para las lecciones 7 y 8 del curso 'Django a escala: arquitectura, consultas y tareas'. Unos 14 minutos. Ejecuta los comandos desde la raíz del playground. Este lab ejecuta **Celery real** (la versión fijada) en modo eager: las tareas corren dentro del proceso de la prueba, con reintentos, pero sin broker ni worker.

## Tarea

Abre `tasks.py`. El punto de partida envía de inmediato, no reintenta y se fía del mensaje.

1. `notify_order(order_id)`: `shared_task(bind=True, max_retries=..., soft_time_limit=...)`. Recibe un id. Guarda `ProcessedEvent(key=...)` para que una entrega repetida no envíe nada. Ante `TransportError` reintenta con `self.retry(exc=exc, countdown=...)`.
2. La clave y el envío deben vivir en un solo bloque `transaction.atomic()`. Si no, un envío fallido deja la clave guardada y el pedido ya no se puede enviar nunca.
3. `dispatch_order(order_id)`: actualiza el estado y encola la tarea con `transaction.on_commit`, nunca antes de confirmar.
4. Ejecuta `python -m checks lab-21`.

## Qué muestra este lab y qué no

Muestra: el código de tu tarea, sus argumentos, sus reintentos, una restricción única real y el gancho posterior a la confirmación (capturado por el fixture de pytest-django). No muestra: un broker, una cola que puedas mirar, el prefetch, la confirmación tras la caída de un worker ni dos workers compitiendo. El modo eager no puede perder un mensaje. La lección 9 describe los ejercicios que necesitan Redis y un proceso worker.

## Resultado esperado

La comprobación imprime `PASS lab-21`. Si falla, nombra la prueba y da una pista.

## Compruébalo tú

```
python -m checks lab-21
```

La respuesta de referencia está en `solutions/lab-21-real-celery-eager/`: ábrela cuando la comprobación pase.
