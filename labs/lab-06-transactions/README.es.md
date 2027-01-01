# Laboratorio 6: Mueve y reserva stock sin perder unidades

Lección 6 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-06/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `stock.py`. La tabla `stock(sku, qty)` tiene una regla `CHECK (qty >= 0)`, así que una actualización que baje de cero lanza `sqlite3.IntegrityError`.
2. Completa `move_stock(conn, sku_from, sku_to, qty)`: las dos actualizaciones ocurren dentro de un solo bloque `with conn:`; si el destino no existe o el origen bajaría de cero, no cambia nada y la función devuelve `False`.
3. Completa `reserve(conn, sku, qty)`: un solo `UPDATE ... WHERE qty >= ?` condicional, sin `SELECT` previo, y devuelve si cambió una fila (`rowcount`).
4. Ejecuta `python -m checks lab-06`.

## Resultado esperado

La comprobación imprime `PASS lab-06`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-06
```

La solución de referencia está en `solutions/lab-06-transactions/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
