# Laboratorio 14: Construye un mapa de riesgos de endpoints

Lección 14 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-14/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `risk_map.py` y lee las cuatro reglas.
2. Completa `risk_map(endpoints)`: cada endpoint es un diccionario de datos. Devuelve cadenas ordenadas con la forma `MÉTODO /ruta:CÓDIGO`.
3. Usa solo los datos dados; no adivines los que faltan (trata una clave ausente como falsa).
4. Ejecuta `python -m checks lab-14`.

## Resultado esperado

La comprobación imprime `PASS lab-14`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-14
```

La solución de referencia está en `solutions/lab-14-risk-map/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
