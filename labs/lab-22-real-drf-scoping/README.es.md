# Lab 22: Un viewset real de DRF, acotado al mensajero

Capa de Django real para las lecciones 10 y 11 del curso 'Django a escala: arquitectura, consultas y tareas'. Unos 14 minutos. Ejecuta los comandos desde la raíz del playground. Este lab ejecuta **Django REST framework real** (la versión fijada) a través de su cliente de pruebas.

## Tarea

Abre `api.py`. El punto de partida usa `fields = "__all__"`, un queryset sin acotar y el permiso por defecto del proyecto, que es `AllowAny` a propósito.

1. Permiso: rechaza las peticiones anónimas.
2. Alcance: un mensajero lista y abre solo sus propios pedidos; el pedido de otro es un 404.
3. Serializador: exactamente los campos `id`, `ref`, `status`; `status` es de solo lectura; el mensajero se fija en el servidor, en `perform_create`.
4. Paginación: una clase por número de página con `?page_size=` permitido y limitado a 100.
5. Presupuesto: el listado cuesta como máximo 3 sentencias.
6. Ejecuta `python -m checks lab-22`.

## Qué muestra este lab y qué no

Muestra: el camino real de la petición (rutas, autenticación del cliente de pruebas, permiso, queryset, serializador, paginación) y la respuesta real. No muestra: limitación de tasa, ETag ni versionado (la lección 11 los enseña; un token bucket necesita una caché y un reloj), ni inicio de sesión y tokens reales.

## Resultado esperado

La comprobación imprime `PASS lab-22`. Si falla, nombra la prueba y da una pista.

## Compruébalo tú

```
python -m checks lab-22
```

La respuesta de referencia está en `solutions/lab-22-real-drf-scoping/`: ábrela cuando la comprobación pase.
