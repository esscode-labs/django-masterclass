# Laboratorio 17: Punto de control 2 del proyecto final: asincronía, API y operaciones

Lección 16 del curso «Django Masterclass: construye apps listas para producción». Unos 6 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

1. Abre esta carpeta: `tasks.py`, `api.py`, `webhooks.py` y `logs.py` son el segundo trozo de Kestrel Dispatch. Son texto para leer y editar; nada de esto se ejecuta.
2. Corrige los hallazgos del código inicial: una tarea con un parámetro objeto y sin límites de tiempo, una tarea puesta en cola dentro de una transacción, un serializer que expone todos los campos, un viewset sin permisos y con un queryset sin filtrar, un webhook que confía en cualquiera y procesa repeticiones, y una línea de registro que imprime un token.
3. Conserva cada función y clase que definen los archivos; corrígelas, no las borres.
4. Ejecuta `python -m checks lab-17`.

## Resultado esperado

La comprobación imprime `PASS lab-17`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-17
```

La solución de referencia está en `solutions/lab-17-capstone-cp2/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
