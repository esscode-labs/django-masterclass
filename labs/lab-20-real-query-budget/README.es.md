# Lab 20: Un presupuesto de consultas con el ORM real

Capa de Django real para la lección 5 del curso 'Django a escala: arquitectura, consultas y tareas'. Unos 10 minutos. Ejecuta los comandos desde la raíz del playground. Este lab ejecuta **Django real** con una base SQLite en memoria y pytest-django en un proceso hijo.

## Tarea

Abre `feed.py`. El punto de partida funciona, pero cuesta una consulta por fila.

1. `order_feed()`: el mismo resultado en 2 sentencias SQL como máximo, sean cuantos sean los pedidos (`select_related` para el mensajero, `prefetch_related` para los paquetes).
2. `courier_load()`: el número de pedidos no entregados por mensajero en exactamente 1 sentencia (`annotate` con un `Count` filtrado).
3. Ejecuta `python -m checks lab-20`.

## Qué muestra este lab y qué no

La prueba cuenta sentencias reales con `CaptureQueriesContext`, así que detecta el N+1 igual que lo haría tu propia prueba de presupuesto de consultas. No lee un plan de PostgreSQL: aquí las tablas son diminutas, por lo que no dice nada sobre índices ni tiempos.

## Resultado esperado

La comprobación imprime `PASS lab-20`. Si falla, nombra la prueba y da una pista.

## Compruébalo tú

```
python -m checks lab-20
```

La respuesta de referencia está en `solutions/lab-20-real-query-budget/`: ábrela cuando la comprobación pase.
