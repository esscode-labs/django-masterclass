# Lab 24: Una caché y una guardia contra la estampida con la API de caché real de Django

Capa de Django real para la lección 17 del curso 'Django a escala: arquitectura, consultas y tareas'. Unos 12 minutos. Ejecuta los comandos desde la raíz del playground. Este lab ejecuta **Django real** con su backend de caché en memoria local y pytest-django en un proceso hijo.

## Tarea

Abre `cache_layer.py`.

1. `courier_totals()`: guarda la respuesta en caché con `cache.get_or_set` durante 60 segundos. La primera llamada ejecuta 1 sentencia, las siguientes 0.
2. `invalidate_totals()`: borra la clave, para que la siguiente lectura sea fresca.
3. `refresh_with_lock(key, compute, ...)`: toma un bloqueo con `cache.add` (solo gana una llamada). La ganadora calcula, guarda el valor y siempre libera el bloqueo. La que pierde el bloqueo no calcula y devuelve el valor viejo.
4. Ejecuta `python -m checks lab-24`.

## Qué muestra este lab y qué no

Muestra: las llamadas a la API de caché, el número de consultas cuando hay acierto, la invalidación y el protocolo del bloqueo. No muestra: una caché compartida entre procesos. El backend en memoria local vive dentro de un proceso, así que no puede mostrar a dos workers compitiendo; con Redis, `cache.add` es atómico entre procesos (la lección 17 explica el límite).

## Resultado esperado

La comprobación imprime `PASS lab-24`. Si falla, nombra la prueba y da una pista.

## Compruébalo tú

```
python -m checks lab-24
```

La respuesta de referencia está en `solutions/lab-24-real-caching/`: ábrela cuando la comprobación pase.
