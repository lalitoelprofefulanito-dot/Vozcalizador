# TRASPASO · en qué se quedó el trabajo (máximo 40 líneas)
> Lo actualiza la IA al terminar cada sesión. La siguiente IA lo lee junto con AGENTS.md antes de empezar.

- 05/12/2026 · Claude: motor de voz Voz Accesible 2.5.1 → 2.5.2 en las dos copias (index.html y ejemplo.html) con voz-accesible/sincronizar.py de Organizatones («scroll up» sube; «avanza la pantalla», «siguiente pantalla», «hasta el inicio» desplazan); caché de sw.js renovada. Pruebas: prueba_voz 19/19 · apps.py 45/45 · trampas 69/69.
- Fecha y quién trabajó: 02/12/2026 · Claude
- Qué se pidió: (1) revisar pendientes, mejoras y precios; (2) archivos de Excel para importar y probarlos todos; (3) corregir los repetidos al importar dos veces.
- Qué se cambió: Exportar ahora deja elegir columnas y suma PDF con fotos y Etiquetas con folio (Excel, con copias fijas o por «Cantidad»). Cambio igual en index.html y ejemplo.html; caché de sw.js renovada. Prueba nueva: herramientas/prueba_exportar.py (26/26).
- Importar Excel (segunda parte): fechas de Excel como dd/mm/aaaa, celdas combinadas copiadas a su grupo, decimales limpios, título arriba de los encabezados saltado con aviso, encabezados parecidos emparejados solos. 13 archivos en ejemplos/importar/ (generar_excel_importar.py) y herramientas/prueba_importar.py (116/116; con la versión anterior falla en fechas y encabezados).
- Repetidos al importar: aviso con «solo los nuevos / todos / no importar»; compara solo las columnas que trae el archivo, sin mayúsculas, acentos ni espacios; se cuentan por pares; filas iguales dentro del mismo archivo sí entran.
- Decisiones (implícitas, Eduardo puede cambiarlas): elegir columnas es gratis; PDF con fotos y etiquetas son de la versión completa; las etiquetas llevan solo folio y nombre.
- Pendiente (fases del plan, no hechas):
  - Fase 2: leer el texto de las fotos (Tesseract.js u ML Kit). Necesita descargar 2–4 MB por idioma y probar con fotos reales.
  - Importar Word o PDF (Fase 3).
  - Cobro real (Fase 5): producto «vozcalizador_completa» en Play Console y un servidor que confirme cada compra (la API de bienes digitales 2.0 ya no confirma desde el teléfono; sin confirmación Google reembolsa a los 3 días). Hasta entonces sigue «Simular compra».
  - Publicación (Fase 6): cuenta de desarrollador, empaquetado TWA, prueba cerrada (12 personas, 14 días).
  - Prueba en celular real del micrófono.
  - AGENTS.md dice «membresía»; README y la app dicen pago único. Solo Eduardo corrige la ficha.
- Qué NO tocar: una sola de las dos copias.
- Pruebas: prueba_voz 19/19 · prueba_instalar 18/18 · prueba_exportar 26/26 · prueba_importar 132/132 · auditoría visual 96/96 · ESLint 0 errores.
