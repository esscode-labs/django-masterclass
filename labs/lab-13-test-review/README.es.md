# Laboratorio 13: Revisa un archivo de tests en busca de tests débiles

Lección 13 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-13/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `test_review.py` y lee las cuatro reglas.
2. Completa `review(source)`: analiza el texto con `ast`; solo cuentan las funciones cuyo nombre empieza por `test_`.
3. Devuelve una lista ordenada de cadenas `nombre_del_test:CÓDIGO`.
4. Ejecuta `python -m checks lab-13`.

## Resultado esperado

La comprobación imprime `PASS lab-13`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-13
```

La solución de referencia está en `solutions/lab-13-test-review/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
