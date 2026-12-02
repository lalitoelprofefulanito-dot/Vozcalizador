# Vozcalizador · Acomoda y encuentra por voz — ficha para cualquier IA
> Ficha oficial, aprobada por Eduardo el 01/12/2026. Solo Eduardo autoriza cambiar sus reglas.

Propósito: registrar, explorar y ubicar por voz los objetos de cualquier colección (ropa, despensa, herramientas, archivos, materiales).
Público: cualquier persona; se planea publicar en Google Play con versión gratuita y de pago (membresía).

## Cómo está hecho
- DOS COPIAS de la app que se mantienen a mano: `index.html` (sin datos) y `ejemplo.html` (igual, más el bloque de ejemplos y su propia CLAVE de guardado).
- Todo arreglo se hace en LAS DOS copias en el mismo cambio; el guardián lo exige (marca `[solo-una-copia]` solo si es a propósito).
- Pruebas propias: `herramientas/prueba_voz.py` (19), `prueba_instalar.py` (18), `auditoria_visual.py`.

## Reglas de la app (no cambiar sin permiso de Eduardo)
R1. Los datos se guardan solo en el teléfono de cada persona; la app no los envía a ningún servidor.
R2. Pide almacenamiento permanente al navegador y avisa «No se pudo guardar…» si una escritura falla. No quitar ninguna de las dos cosas.
R3. El micrófono avisa claramente que el reconocimiento de voz necesita internet.
R4. Restaurar un respaldo REEMPLAZA lo que haya; debe pedir confirmación antes.
R5. Cada app muestra solo las órdenes de voz que funcionan en ella.
R6. Letra grande y legible, sin colores pastel ni gris claro.

## Cómo verificar un cambio
- Guardián 4D en verde (incluye: las dos copias cambian juntas y las pruebas de voz e instalación).
- Casos de `tests/casos.md` con resultado real pegado.

## Nunca
- Cambiar una sola copia de la app.
- Modificar pruebas sin la marca `[pruebas-aprobadas]`.
- Cambios de más de 400 líneas en un solo paso. Excepción: Eduardo puede aprobar un cambio grande (p. ej. una actualización del motor de voz) con la marca `[cambio-grande-aprobado]` en el título al integrarlo; la IA nunca escribe esa marca.

## Trabajo con varias IA
Leer esta ficha y `TRASPASO.md` antes de empezar; actualizar `TRASPASO.md` al terminar.
