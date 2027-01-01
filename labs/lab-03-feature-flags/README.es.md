# Laboratorio 3: Revisa un registro de feature flags

Lección 3 del curso «Django Masterclass: construye apps listas para producción». Unos 7 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-03/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `flag_lint.py` y lee las cuatro reglas.
2. Completa `lint(flags, today)`: `flags` es una lista de diccionarios; `today` es un número de día.
3. Devuelve una lista ordenada de cadenas `nombre:CÓDIGO`. Un flag con `permanent` en verdadero no necesita caducidad.
4. Ejecuta `python -m checks lab-03`.

## Resultado esperado

La comprobación imprime `PASS lab-03`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-03
```

La solución de referencia está en `solutions/lab-03-feature-flags/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
