# Laboratorio 10: Revisa serializers y viewsets de DRF

Lección 10 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-10/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `drf_scan.py` y lee las tres reglas.
2. Completa `scan(source)`: analiza el texto con `ast` y visita cada clase.
3. Una clase cuenta como viewset cuando el nombre de una de sus bases termina en `ViewSet` o `APIView`.
4. Ejecuta `python -m checks lab-10`.

## Resultado esperado

La comprobación imprime `PASS lab-10`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-10
```

La solución de referencia está en `solutions/lab-10-drf-scan/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
