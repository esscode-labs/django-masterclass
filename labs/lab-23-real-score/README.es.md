# Lab 23: La nota de comportamiento

Lección 16 del curso 'Django a escala: arquitectura, consultas y tareas'. Unos 3 minutos. Ejecuta los comandos desde la raíz del playground.

## Tarea

1. Este lab no tiene archivo de partida. Califica los labs 19 a 22 y el lab 24.
2. Ejecuta `python -m checks lab-23`. Imprime tres notas sobre 100: datos (labs 19, 20 y 24), trabajo en segundo plano (lab 21) y API (lab 22).
3. Cada prueba real que falla baja su grupo y se nombra.
4. La meta es 100, 100, 100.

## En qué se diferencia del lab 18

El lab 18 lee el texto de los archivos de tu capstone contra quince reglas: un patrón legal que no reconoce puede aprobar o suspender. El lab 23 ejecuta tu código contra Django, Celery y DRF reales, así que cada punto es un comportamiento que ocurrió. Ambas son notas del curso sobre un proyecto pequeño, no una auditoría de un sistema de producción.

## Resultado esperado

La comprobación imprime `PASS lab-23`.

## Compruébalo tú

```
python -m checks lab-23
```
