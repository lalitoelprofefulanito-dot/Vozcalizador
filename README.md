# Vozcalizador · Acomoda y encuentra por voz

App web para registrar, explorar y ubicar por voz los objetos de cualquier colección: ropa, despensa, herramientas, archivos, materiales.

**Para quién:** personas adultas que organizan la casa, un negocio, una oficina o un plantel. No pide nombre ni correo; todo se guarda en el aparato.

## Gratis y versión completa (30/11/2026)
Vozcalizador es gratis y tiene una **versión completa de pago único: 79 pesos, sin suscripción** (producto de Google Play `vozcalizador_completa`). Se eligió pago único porque es una herramienta: no depende de contenido nuevo cada mes. La tabla completa de lo que abre está en **Más › Ajustes y plan**. Exportar a Excel, el respaldo, borrar y el control por voz siempre son gratis: los datos nunca se bloquean.

Hoy la compra es una **vista previa**: «Simular compra» abre la versión completa en el aparato sin cobrar. El cobro real se conecta con la facturación de Google Play cuando la app esté en la tienda; la compra quedará ligada a la cuenta de Google y se recuperará al cambiar de teléfono.

- **App:** https://lalitoelprofefulanito-dot.github.io/Vozcalizador/
- **Versión con ejemplos** (para probar todas las funciones): https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplo.html

## Cómo usarla en el celular
1. Abra la dirección de la app en **Google Chrome**.
2. Para instalarla: la app lo ofrece arriba (**Instalar**, con «Ahora no») y siempre en **Más › Instalar en este aparato**; en iPhone o iPad ese botón explica «Compartir → Agregar a pantalla de inicio». Ya instalada, abre sin internet. La versión de prueba (`ejemplo.html`) también se instala, como app aparte con su ícono «PRUEBA» y sus propios datos.
3. La primera vez que toque 🎙, Chrome pide permiso para el micrófono: elija **Permitir**. El reconocimiento de voz del navegador necesita internet.

## Manejar la app con la voz
Las órdenes están escritas en **📋 Ver todas las órdenes de voz** (en la bienvenida y en Más › Ajustes y plan) y en el botón «📋 Qué decir» de la franja del micrófono. Para moverse basta hablar natural: «baja la pantalla», «bájale tantito», «más abajo», «sube», «hasta arriba», «regresa». (Motor común Voz Accesible 2.5, el mismo de Organizatones, NoteKiebres, EVAU, Tandas de acomodo y El cajero; la ayuda se titula «Órdenes de voz de Vozcalizador» y solo muestra ejemplos de esta app.) Desde la 2.5 (30/11/2026): no obedece negaciones («no borres…»), explica en vez de ejecutar las preguntas «¿cómo puedo…?», y «háblame» lee los avisos en voz alta.

En la bienvenida (**🎤 Manejar la app con la voz**) o en **Más › Ajustes y plan › Accesibilidad** se enciende el control de toda la app por voz: «abre ubicar», «toca el micrófono» (y al terminar de dictar, «terminar dictado»), «toca identificar», «toca escuchar», «escribe Martillo en nombre», «elige … en …», «baja la pantalla», «regresa», «ayuda». Sirve para no tocar la pantalla o para teléfonos con la pantalla dañada: se elige **dónde va el micrófono** («pon el micrófono arriba a la izquierda») y si es **grande**. Lo que borra pide «sí, confirmar». Es gratis en las dos versiones y se recuerda en el teléfono (no viaja en el respaldo). Con el micrófono encendido, la barra «Te escucho» es una franja abajo (o arriba) con el micrófono dentro, y la app se acorta lo que mide: las pestañas y los diálogos quedan a la vista. Usa el motor común Voz Accesible 2.5 (entre las marcas `/*VOZ-ACCESIBLE-INICIO*/` y `/*VOZ-ACCESIBLE-FIN*/`; se actualiza con `voz-accesible/sincronizar.py` del repositorio Organizatones_para_Preguntones); las pruebas automáticas están en `herramientas/prueba_voz.py` y `herramientas/auditoria_visual.py`.

## Texto en pantalla
Los párrafos de las pantallas se justifican con división de palabras en español, los títulos y su párrafo de entrada se centran y los botones grandes ocupan todo el ancho; en computadora la columna de la app se amplía de 480 a 760 px para no dejar los costados vacíos. Solo cambia la presentación: ningún texto se modificó y la impresión queda igual.

## Exportar (02/12/2026)
En **Más › Exportar** se eligen el formato y **las columnas que salen** (casillas; siempre queda al menos una).
- **Gratis:** Excel y CSV, siempre, con todas sus columnas o las que se elijan.
- **Versión completa:** Word con fotos; **PDF con fotos** (la app arma una hoja con la foto de cada objeto y abre la ventana de impresión del navegador, donde se elige «Guardar como PDF»; no usa internet); y **Etiquetas con folio (Excel)**: una fila por etiqueta, con folio y nombre, sin celdas vacías, para imprimir en tiras o en una impresora de etiquetas. Se elige cuántas etiquetas de cada objeto o, si la colección tiene el campo «Cantidad», una por cada unidad (lo que no es número cuenta como 1; máximo 999 por objeto).

## Importar desde Excel (02/12/2026)
**Más › Importar archivo** lee la primera hoja de un .xlsx (o un CSV con comas o punto y coma). La app empareja sola cada columna con un dato de la colección, también cuando el encabezado es parecido («Mueble» → «Mueble o armario», «Prenda» o «Producto» → Nombre); la persona lo puede cambiar antes de importar. Las fechas de Excel llegan como fecha (dd/mm/aaaa), las celdas combinadas se copian a todo su grupo, los decimales salen limpios y, si arriba de los encabezados hay un título, se salta con un aviso. Cada objeto recibe un folio nuevo.

**Repetidos (02/12/2026):** antes de importar, la app compara cada fila con los objetos que ya están en la colección, solo en las columnas que trae el archivo y sin distinguir mayúsculas, acentos ni espacios de sobra. Si encuentra iguales, muestra cuántos y cuáles, y deja elegir: **Importar solo los nuevos**, **Importar todos de todos modos** o **No importar**. Se cuentan por pares: si la colección tiene 2 iguales y el archivo 3, solo 1 es nuevo. Dos filas iguales dentro del mismo archivo no se toman como repetidas (pueden ser dos piezas iguales). Un objeto con otro lugar u otro dato ya es distinto.

Archivos de prueba en `ejemplos/importar/` (se regeneran con `herramientas/generar_excel_importar.py`). Cada uno va con la colección de ejemplo del mismo tipo:
- [01-despensa-fechas-y-cantidades.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/01-despensa-fechas-y-cantidades.xlsx) · Despensa: fechas de caducidad guardadas como fecha y cantidades numéricas.
- [02-ropa-encabezados-distintos.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/02-ropa-encabezados-distintos.xlsx) · Ropa y calzado: encabezados con otras palabras («Prenda», «Mueble», «Dueño»).
- [03-herramientas-varias-hojas.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/03-herramientas-varias-hojas.xlsx) · Herramientas de la casa: tres hojas: se lee la primera.
- [04-botiquin-celdas-y-filas-vacias.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/04-botiquin-celdas-y-filas-vacias.xlsx) · Botiquín: filas y celdas vacías, una fila sin nombre y una columna sin título.
- [05-documentos-textos-especiales.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/05-documentos-textos-especiales.xlsx) · Documentos de la casa: acentos, ñ, comillas, saltos de línea, emojis y textos largos.
- [06-cables-formulas-y-numeros.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/06-cables-formulas-y-numeros.xlsx) · Cables, cargadores y aparatos: fórmulas, verdadero/falso, decimales y claves con ceros a la izquierda.
- [07-mudanza-celdas-combinadas.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/07-mudanza-celdas-combinadas.xlsx) · Mudanza: celdas combinadas.
- [08-almacen-1000-filas.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/08-almacen-1000-filas.xlsx) · Almacén de empaque: 1,000 filas con tres niveles de lugar.
- [09-tiendita-precios-con-formato.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/09-tiendita-precios-con-formato.xlsx) · Mercancía de la tiendita: precios con formato de moneda y una columna que no existe en la colección.
- [10-plantas-titulo-arriba.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/10-plantas-titulo-arriba.xlsx) · Plantas y semillas: un título arriba de los encabezados.
- [11-error-solo-encabezados.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/11-error-solo-encabezados.xlsx) · cualquiera: solo encabezados: debe avisar.
- [12-error-no-es-excel.xlsx](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/12-error-no-es-excel.xlsx) · cualquiera: no es un Excel: debe avisar.
- [13-error-excel-antiguo.xls](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/importar/13-error-excel-antiguo.xls) · cualquiera: Excel antiguo (.xls): debe pedir .xlsx.

## Respaldos de ejemplo
Diez colecciones completas para probar «Restaurar un respaldo» (Ajustes › Respaldo, o en la bienvenida). Cada una trae de 12 a 14 objetos con folio, 4 imágenes de muestra y 2 búsquedas en el historial. Restaurar reemplaza lo que haya en la app: descargue antes su propio respaldo si quiere conservarlo.

- [Ropa y calzado](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-01-ropa-y-calzado.json)
- [Despensa](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-02-despensa.json)
- [Herramientas de la casa](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-03-herramientas.json)
- [Botiquín](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-04-botiquin.json)
- [Documentos de la casa](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-05-documentos.json)
- [Cables, cargadores y aparatos](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-06-cables-y-aparatos.json)
- [Mudanza](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-07-mudanza.json)
- [Almacén de empaque](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-08-almacen.json)
- [Mercancía de la tiendita](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-09-tiendita.json)
- [Plantas y semillas](https://lalitoelprofefulanito-dot.github.io/Vozcalizador/ejemplos/Vozcalizador-respaldo-ejemplo-10-plantas-y-semillas.json)

En el celular: toque el enlace y elija «Descargar» (si Chrome muestra el texto del archivo, use el menú ⋮ › Descargar). Después, en la app: Ajustes › Restaurar un respaldo › elija el archivo en «Descargas».

## Archivos
- `index.html`: la app (versión sin datos).
- `ejemplo.html`: la misma app con un botón para cargar ejemplos y simular la compra.
- `ejemplos/`: los diez respaldos de ejemplo.
- `herramientas/prueba_voz.py`: prueba automática del control por voz (Playwright + Chrome).
- `herramientas/prueba_importar.py`: importa los 13 archivos de `ejemplos/importar/`, una ida y vuelta, los repetidos y un CSV con punto y coma en las dos copias (132 revisiones).
- `herramientas/prueba_exportar.py`: prueba de Exportar en las dos copias (columnas, etiquetas con copias, PDF con fotos y candados), 26 revisiones.
- `herramientas/prueba_instalar.py`: prueba de instalación de las dos versiones; `herramientas/icono_prueba.py` genera `icono-prueba-*.png`; `manifest-ejemplo.webmanifest` es el manifiesto de la versión de prueba.
- `sw.js`, `manifest.webmanifest`, `icono-192.png`, `icono-512.png`: lo que permite instalarla y abrirla sin internet.

Los datos se guardan solo en el teléfono de cada persona; la app no los envía a ningún servidor.
