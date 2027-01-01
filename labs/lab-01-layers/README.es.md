# Laboratorio 1: Revisa un proyecto en busca de saltos entre capas

Lección 1 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-01/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `layer_scan.py` y lee las tres reglas.
2. Completa `scan(files)`: `files` asocia una ruta como `dispatch/views.py` con su código fuente. Analiza cada fuente con el módulo estándar `ast`.
3. Devuelve una lista ordenada de cadenas con la forma `ruta:CÓDIGO`; una lista vacía significa que no hay hallazgos.
4. Ejecuta `python -m checks lab-01`.

## Resultado esperado

La comprobación imprime `PASS lab-01`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-01
```

La solución de referencia está en `solutions/lab-01-layers/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
