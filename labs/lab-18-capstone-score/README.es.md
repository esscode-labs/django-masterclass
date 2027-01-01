# Laboratorio 18: Calificación del proyecto final: tres notas

Lección 16 del curso «Django Masterclass: construye apps listas para producción». Unos 2 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor ni con una red, y no hace falta tener Django instalado.

## Tarea

1. Este laboratorio no tiene archivo inicial. Califica el trabajo que hiciste en los laboratorios 16 y 17.
2. Ejecuta `python -m checks lab-18`. Imprime tres notas sobre 100: arquitectura, datos y asincronía, y API y operaciones.
3. Cada hallazgo que siga abierto baja una nota y se nombra con una pista. La meta es 100, 100, 100.
4. Las notas son una puntuación del curso de quince reglas, no una auditoría de seguridad de un proyecto real.

## Resultado esperado

La comprobación imprime `PASS lab-18`. Una comprobación que falla nombra lo que difiere y da una pista.

## Compruébalo

```
python -m checks lab-18
```

La solución de referencia está en `solutions/lab-18-capstone-score/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; revisa la documentación de las versiones de Django, DRF y Celery que uses antes de confiar en ella.
