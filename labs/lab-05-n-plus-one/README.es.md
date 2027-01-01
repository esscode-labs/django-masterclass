# Laboratorio 5: Reduce un listado de muchas consultas a una

Lección 5 del curso «Django Masterclass: construye apps listas para producción». Unos 7 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-05/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `orders_query.py`. El código inicial devuelve las filas correctas, pero hace una pregunta extra por cada pedido: el clásico N+1.
2. Reescribe `orders_with_customers(conn)` para que envíe exactamente un `SELECT` con un `JOIN` y devuelva tuplas `(order_id, customer_name, total_cents)` ordenadas por id de pedido.
3. La comprobación cuenta los `SELECT` que envía tu función y falla cuando el número supera el presupuesto de 1.
4. Ejecuta `python -m checks lab-05`.

## Resultado esperado

La comprobación imprime `PASS lab-05`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-05
```

La solución de referencia está en `solutions/lab-05-n-plus-one/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
