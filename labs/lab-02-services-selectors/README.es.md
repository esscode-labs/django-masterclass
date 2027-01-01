# Laboratorio 2: Audita servicios y selectores

Lección 2 del curso «Django Masterclass: construye apps listas para producción». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

Fixture: `data/fixtures/dj/lab-02/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `service_audit.py` y lee las tres reglas.
2. Completa `audit(files)`: `files` asocia `selectors.py` y `services.py` (con cualquier carpeta delante) con su código fuente.
3. Cuenta las llamadas de escritura dentro de cada función con `ast.walk`; un bloque `with transaction.atomic():` o un decorador `@transaction.atomic` hace segura la función.
4. Ejecuta `python -m checks lab-02`.

## Resultado esperado

La comprobación imprime `PASS lab-02`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-02
```

La solución de referencia está en `solutions/lab-02-services-selectors/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
