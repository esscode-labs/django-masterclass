# Laboratorio 9: Decide qué debe hacer ahora un trabajo programado

Lección 9 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-09/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `schedule.py` y lee las cinco respuestas que puede recibir un trabajo.
2. Completa `decide(job, now)` para que cada escenario reciba la palabra correcta. El orden importa: comprueba primero si hay un trabajo en ejecución.
3. Piensa en los simulacros de fallo de la lección: un trabajo atascado, un solapamiento, una ejecución fallida que debe reintentarse antes del intervalo completo.
4. Ejecuta `python -m checks lab-09`.

## Resultado esperado

La comprobación imprime `PASS lab-09`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-09
```

La solución de referencia está en `solutions/lab-09-scheduled-jobs/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
