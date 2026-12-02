# Casos de prueba · Vozcalizador (complementan prueba_voz.py y prueba_instalar.py)
> Tabla de Eduardo: la IA la lee, no la cambia (marca `[pruebas-aprobadas]`).
> «Resultado esperado» lo propuso Claude; Eduardo confirma (✔) o corrige.

| # | Situación | Datos de entrada | Resultado esperado | ✔ |
|---|---|---|---|---|
| 1 | Guardar y recargar | Registrar «Chamarra de mezclilla» en Caja 1 › Repisa 2; recargar | Sigue registrada en ese lugar | |
| 2 | Encontrar por voz | Decir «¿dónde está la chamarra?» | Responde Caja 1 › Repisa 2 | |
| 3 | Nombres parecidos | Dos suéteres registrados; buscar «suéter» | Pregunta cuál de los dos | |
| 4 | Restaurar respaldo | Restaurar el ejemplo «Despensa» | Pide confirmación; después quedan los objetos de Despensa | |
| 5 | Copias separadas | Usar index.html y luego ejemplo.html en el mismo navegador | Cada versión conserva sus propios datos | |
| 6 | Guardado que falla | Navegador sin espacio | Aviso «No se pudo guardar en este dispositivo…» | |
| 7 | Micrófono sin internet | Modo avión y tocar 🎙 | Aviso de que la voz necesita internet | |
| 8 | Sin internet | Modo avión con la app instalada | Abre y permite buscar lo registrado | |
