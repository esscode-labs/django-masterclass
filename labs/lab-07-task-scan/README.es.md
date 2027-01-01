# Laboratorio 7: Revisa un archivo de tareas en busca de tareas riesgosas

Lección 7 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-07/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `task_scan.py` y lee las tres reglas.
2. Completa `scan(source)`: analiza el texto con `ast`; busca funciones con un decorador `shared_task` o `task`.
3. Una llamada `.delay(` o `.apply_async(` dentro de `with transaction.atomic():` es la tercera regla.
4. Ejecuta `python -m checks lab-07`.

## Resultado esperado

La comprobación imprime `PASS lab-07`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-07
```

La solución de referencia está en `solutions/lab-07-task-scan/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
