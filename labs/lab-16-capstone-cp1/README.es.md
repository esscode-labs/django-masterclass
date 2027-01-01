# Laboratorio 16: Punto de control 1 del proyecto final: arquitectura y datos

Lección 16 del curso «Django Masterclass: construye apps listas para producción». Unos 6 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

1. Abre esta carpeta: `models.py`, `selectors.py`, `services.py` y `views.py` son un trozo pequeño del proyecto ficticio Kestrel Dispatch. Los archivos son texto para leer y editar; nada de esto se ejecuta.
2. Corrige los seis hallazgos del código inicial: una vista que toca `.objects`, un servicio que recibe `request`, un selector que escribe, una consulta dentro de un bucle, un servicio con dos escrituras y sin transacción, y SQL armado con texto del usuario. `models.py` no necesita cambios.
3. Conserva cada función que definen los archivos (el verificador las busca); corrígelas, no las borres.
4. Ejecuta `python -m checks lab-16`.

## Resultado esperado

La comprobación imprime `PASS lab-16`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-16
```

La solución de referencia está en `solutions/lab-16-capstone-cp1/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
