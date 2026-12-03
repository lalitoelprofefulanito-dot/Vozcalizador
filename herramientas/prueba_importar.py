"""Prueba de «Importar archivo» de Vozcalizador con los Excel de ejemplos/importar/ (index.html y ejemplo.html).
Cada archivo se importa en su colección vacía (sale del respaldo de ejemplo del mismo tipo), como lo haría una persona, y se revisa
el resultado en la vista previa de Exportar: emparejado de columnas, fechas, números, fórmulas, celdas vacías o combinadas, varias hojas,
textos especiales, título arriba, 1,000 filas, errores, ida y vuelta (exportar y volver a importar) y CSV con punto y coma.
Uso, desde la carpeta del repositorio: python3 herramientas/generar_excel_importar.py && python3 herramientas/prueba_importar.py"""
import asyncio, json, os, pathlib, subprocess, sys, tempfile, time
from playwright.async_api import async_playwright
RAIZ = pathlib.Path(__file__).resolve().parent.parent
IMP = RAIZ / 'ejemplos' / 'importar'
B = 'http://localhost:8771/'
ok = []
def chk(n, c, extra=''):
    ok.append(bool(c)); print(('OK   ' if c else 'FALLA'), n, '' if c else extra)

def vacia(ejemplo):
    """Respaldo con la colección de ese tipo, sin objetos."""
    d = json.load(open(RAIZ / 'ejemplos' / f'Vozcalizador-respaldo-ejemplo-{ejemplo}.json', encoding='utf-8'))
    c = d['datos']['colecciones'][0]; c['objetos'] = []; c['folioSig'] = 1
    d['datos']['colecciones'] = [c]; d['datos'].pop('historial', None)
    f = pathlib.Path(tempfile.mkdtemp()) / 'vacia.json'; f.write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8'); return str(f)

# archivo: (colección, objetos que deben entrar, {(fila, columna): valor esperado en Exportar}, emparejado esperado {encabezado: destino}, texto del aviso)
CASOS = {
    '01-despensa-fechas-y-cantidades.xlsx': ('02-despensa', 15, {(1, 'Nombre'): 'Arroz', (1, 'Caducidad'): '31/01/2027', (15, 'Caducidad'): '26/03/2028', (1, 'Categoría'): 'Granos'}, {}, ''),
    '02-ropa-encabezados-distintos.xlsx': ('01-ropa-y-calzado', 8, {(1, 'Nombre'): 'Chamarra de mezclilla', (1, 'Mueble o armario'): 'Clóset', (1, 'Dueño o persona'): 'Ana', (8, 'Talla'): '24'},
                                          {'Prenda': 'Nombre', 'Mueble': 'Lugar: Mueble o armario', 'Dueño': 'Dueño o persona', 'Color': 'Qué es: Color'}, ''),
    '03-herramientas-varias-hojas.xlsx': ('03-herramientas', 10, {(1, 'Nombre'): 'Martillo de uña', (3, 'Medidas'): '1/4"', (8, 'Notas'): 'Falta la de 3/8'}, {}, ''),
    '04-botiquin-celdas-y-filas-vacias.xlsx': ('04-botiquin', 6, {(2, 'Nombre'): 'Gasas estériles', (2, 'Caducidad'): '', (3, 'Contenedor'): '', (6, 'Nombre'): 'Suero oral'},
                                               {'Columna 3': '(no importar)'}, ''),
    '05-documentos-textos-especiales.xlsx': ('05-documentos', 6, {(1, 'Nombre'): 'Acta de nacimiento de Iñaki', (2, 'Nombre'): 'Escrituras de la casa', (2, 'Carpeta'): 'Carpeta "Casa"',
                                                                   (3, 'Nombre'): 'Póliza de seguro 📄', (3, 'Notas'): 'Vence en junio\nRenovar con el agente'}, {}, ''),
    '06-cables-formulas-y-numeros.xlsx': ('06-cables-y-aparatos', 7, {(1, 'Notas'): 'Clave 0007 · 2.5 m', (3, 'Estado'): 'No', (1, 'Estado'): 'Sí', (7, 'Cajón'): '0012', (7, 'Notas'): '0.3'}, {}, ''),
    '07-mudanza-celdas-combinadas.xlsx': ('07-mudanza', 7, {(2, 'Habitación o área'): 'Cocina', (2, 'Caja'): 'Caja 1', (3, 'Habitación o área'): 'Cocina', (3, 'Caja'): 'Caja 2',
                                                            (5, 'Habitación o área'): 'Estudio', (7, 'Caja'): 'Caja 5'}, {}, ''),
    '08-almacen-1000-filas.xlsx': ('08-almacen', 1000, {(1, 'Nombre'): 'Artículo 0001 ferretería'}, {}, ''),
    '09-tiendita-precios-con-formato.xlsx': ('09-tiendita', 6, {(1, 'Precio de venta'): '22.5', (5, 'Precio de venta'): '12.75', (4, 'Cantidad'): '0'}, {'Proveedor': '(no importar)'}, ''),
    '10-plantas-titulo-arriba.xlsx': ('10-plantas-y-semillas', 5, {(1, 'Nombre'): 'Albahaca', (5, 'Fecha de siembra'): '2025'}, {}, 'Se saltó lo que estaba arriba de los encabezados'),
}
ERRORES = {'11-error-solo-encabezados.xlsx': 'al menos una fila de datos', '12-error-no-es-excel.xlsx': 'No se pudo leer ese archivo de Excel',
           '13-error-excel-antiguo.xls': 'Excel antiguo (.xls)'}

async def a_importar(pg):
    await pg.click('[data-p=mas]'); await pg.wait_for_timeout(200); await pg.click('#cuerpo [data-p=importar]'); await pg.wait_for_timeout(200)

async def tabla_exportar(pg):
    await pg.click('[data-p=mas]'); await pg.wait_for_timeout(200); await pg.click('#cuerpo [data-p=exportar]'); await pg.wait_for_timeout(300)
    return await pg.evaluate("Array.from(document.querySelectorAll('#vistaExp tr')).map(r=>Array.from(r.children).map(x=>x.textContent))")

async def abrir(b, pagina, coleccion):
    ctx = await b.new_context(viewport={'width': 390, 'height': 800}, accept_downloads=True); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(B + pagina); await pg.wait_for_timeout(900)
    await pg.set_input_files('#archivoResp', vacia(coleccion)); await pg.wait_for_timeout(400)
    if await pg.locator('#sC').count(): await pg.click('#sC'); await pg.wait_for_timeout(700)
    return ctx, pg, errs

async def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8771', '--directory', str(RAIZ)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'))
            for pagina in ['index.html', 'ejemplo.html']:
                for nombre, (coleccion, n, celdas, emparejado, nota) in CASOS.items():
                    ctx, pg, errs = await abrir(b, pagina, coleccion)
                    await a_importar(pg); await pg.set_input_files('#arch', str(IMP / nombre)); await pg.wait_for_timeout(1000)
                    mapa = dict(await pg.evaluate("Array.from(document.querySelectorAll('#mapa select')).map(s=>[s.labels[0].textContent,s.value])"))
                    mal = {k: (v, mapa.get(k)) for k, v in emparejado.items() if mapa.get(k) != v}
                    if 'Nombre' in mapa and not emparejado: mal.update({k: (k, v) for k, v in mapa.items() if k == 'Nombre' and v != 'Nombre'})
                    chk(f'{pagina} · {nombre}: columnas emparejadas', not mal and 'Nombre' in mapa.values(), str(mal or mapa))
                    if nota: chk(f'{pagina} · {nombre}: avisa «{nota}»', nota in await pg.inner_text('#mapa'))
                    t0 = time.time(); await pg.click('#hacerImp'); await pg.wait_for_selector('#avisoGlobal.bien', timeout=15000); seg = time.time() - t0
                    chk(f'{pagina} · {nombre}: se importan {n} objetos', f'Se importaron {n} objetos' in await pg.inner_text('#avisoGlobal'), await pg.inner_text('#avisoGlobal'))
                    if n >= 1000: chk(f'{pagina} · {nombre}: importa 1,000 filas en menos de 5 s ({seg:.1f} s)', seg < 5)
                    t = await tabla_exportar(pg); cab = t[0]
                    mal = {f'{k[0]}·{k[1]}': (v, t[k[0]][cab.index(k[1])] if k[0] < len(t) and k[1] in cab else '¿?') for k, v in celdas.items()
                           if not (k[0] < len(t) and k[1] in cab and t[k[0]][cab.index(k[1])] == v)}
                    chk(f'{pagina} · {nombre}: valores correctos', not mal, str(mal))
                    folios = [f[0] for f in t[1:]]
                    chk(f'{pagina} · {nombre}: cada objeto con folio distinto', len(set(folios)) == len(folios) and all(folios))
                    chk(f'{pagina} · {nombre}: sin errores de JavaScript', not errs, str(errs[:2]))
                    await ctx.close()
                for nombre, texto in ERRORES.items():
                    ctx, pg, errs = await abrir(b, pagina, '02-despensa')
                    await a_importar(pg); await pg.set_input_files('#arch', str(IMP / nombre)); await pg.wait_for_timeout(900)
                    av = await pg.inner_text('#avisoGlobal')
                    chk(f'{pagina} · {nombre}: avisa el problema y no importa nada', texto in av and await pg.locator('#hacerImp').count() == 0 and not errs, av + str(errs[:1]))
                    await ctx.close()
                # Ida y vuelta: lo que la app exporta a Excel se vuelve a importar igual.
                ctx, pg, errs = await abrir(b, pagina, '03-herramientas')
                await a_importar(pg); await pg.set_input_files('#arch', str(IMP / '03-herramientas-varias-hojas.xlsx')); await pg.wait_for_timeout(800); await pg.click('#hacerImp'); await pg.wait_for_timeout(500)
                antes = await tabla_exportar(pg)
                async with pg.expect_download() as d: await pg.click('#desc')
                ruta = pathlib.Path(tempfile.mkdtemp()) / 'exportado.xlsx'; await (await d.value).save_as(str(ruta))
                await pg.click('[data-p=mas]'); await pg.wait_for_timeout(200); await pg.click('#cuerpo [data-p=ajustes]'); await pg.wait_for_timeout(300)   # Ajustes › Restaurar un respaldo
                await pg.set_input_files('#archivoResp', vacia('03-herramientas')); await pg.wait_for_timeout(400)
                if await pg.locator('#sC').count(): await pg.click('#sC'); await pg.wait_for_timeout(700)
                await a_importar(pg); await pg.set_input_files('#arch', str(ruta)); await pg.wait_for_timeout(800)
                mapa = dict(await pg.evaluate("Array.from(document.querySelectorAll('#mapa select')).map(s=>[s.labels[0].textContent,s.value])"))
                chk(f'{pagina} · ida y vuelta: la columna Folio no se importa y las demás se emparejan solas', mapa.get('Folio') == '(no importar)' and list(mapa.values()).count('(no importar)') == 1, str(mapa))
                await pg.click('#hacerImp'); await pg.wait_for_timeout(500); despues = await tabla_exportar(pg)
                chk(f'{pagina} · ida y vuelta: queda igual que antes de exportar', despues == antes, str([a for a, z in zip(antes, despues) if a != z][:2]))
                await ctx.close()
                # Repetidos: importar dos veces el mismo archivo avisa y deja elegir.
                ctx, pg, errs = await abrir(b, pagina, '03-herramientas')
                async def importa(ruta):
                    await a_importar(pg); await pg.set_input_files('#arch', str(ruta)); await pg.wait_for_timeout(800); await pg.click('#hacerImp'); await pg.wait_for_timeout(400)
                async def cuantos(): return len(await tabla_exportar(pg)) - 1
                await importa(IMP / '03-herramientas-varias-hojas.xlsx')
                chk(f'{pagina} · repetidos: la primera vez entra sin preguntar', await pg.locator('#tRep').count() == 0 and await cuantos() == 10)
                await importa(IMP / '03-herramientas-varias-hojas.xlsx')
                tit = await pg.inner_text('#tRep') if await pg.locator('#tRep').count() else ''
                chk(f'{pagina} · repetidos: el mismo archivo otra vez avisa que todos ya están', 'Todos estos objetos ya están' in tit and await pg.locator('#impNuevos').count() == 0, tit)
                await pg.click('#impNo'); await pg.wait_for_timeout(200)
                chk(f'{pagina} · repetidos: «No importar» deja la colección igual', 'No se importó nada' in await pg.inner_text('#avisoGlobal') and await cuantos() == 10)
                # Mismo contenido con mayúsculas, acentos y espacios distintos, un objeto con otro cajón y dos nuevos.
                csv = pathlib.Path(tempfile.mkdtemp()) / 'herramientas.csv'
                csv.write_text('Nombre,Mueble o armario,Cajón,Categoría,Estado,Medidas,Notas\n'
                               '  MARTILLO DE UÑA ,caja de herramientas,1,golpe,bueno,16 OZ,\n'
                               'FLEXOMETRO,Cajon de la cocina,1,Medicion,bueno,5 m,\n'
                               'Desarmador de cruz,Caja de herramientas,3,Desarmadores,Bueno,#2,\n'
                               'Serrucho,Repisa del patio,1,Corte,Bueno,,\nLijas,Cajón de la cocina,2,Abrasivos,Bueno,,\n', encoding='utf-8')
                await importa(csv)
                tit = await pg.inner_text('#tRep') if await pg.locator('#tRep').count() else ''
                chk(f'{pagina} · repetidos: cuenta 2 de 5 (sin distinguir mayúsculas, acentos ni espacios; otro cajón ya es otro objeto)', '2 de 5 objetos ya están' in tit and 'Martillo' in (await pg.inner_text('#capa')).title(), tit)
                await pg.click('#impNuevos'); await pg.wait_for_timeout(300)
                av = await pg.inner_text('#avisoGlobal')
                chk(f'{pagina} · repetidos: «solo los nuevos» importa 3 y dice cuántos omitió', 'Se importaron 3 objetos' in av and 'Se omitieron 2' in av and await cuantos() == 13, av)
                await importa(IMP / '03-herramientas-varias-hojas.xlsx'); await pg.click('#impTodos'); await pg.wait_for_timeout(300)
                chk(f'{pagina} · repetidos: «Importar todos de todos modos» los vuelve a meter', 'Se importaron 10 objetos.' in await pg.inner_text('#avisoGlobal') and await cuantos() == 23)
                t = await tabla_exportar(pg); fol = [f[0] for f in t[1:]]
                chk(f'{pagina} · repetidos: los que se meten de nuevo reciben folio propio', len(set(fol)) == len(fol))
                # Dos filas iguales dentro del mismo archivo, en una colección vacía, no son repetidos (pueden ser dos piezas iguales).
                await pg.click('[data-p=mas]'); await pg.wait_for_timeout(200); await pg.click('#cuerpo [data-p=ajustes]'); await pg.wait_for_timeout(300)
                await pg.set_input_files('#archivoResp', vacia('03-herramientas')); await pg.wait_for_timeout(400)
                if await pg.locator('#sC').count(): await pg.click('#sC'); await pg.wait_for_timeout(700)
                dos = pathlib.Path(tempfile.mkdtemp()) / 'dos.csv'; dos.write_text('Nombre,Cajón\nPinza,1\nPinza,1\n', encoding='utf-8')
                await importa(dos)
                chk(f'{pagina} · repetidos: dos filas iguales del mismo archivo entran las dos', await pg.locator('#tRep').count() == 0 and await cuantos() == 2 and not errs, str(errs[:1]))
                await ctx.close()
                # CSV como lo guarda Excel en español: punto y coma, BOM y comillas.
                csv = pathlib.Path(tempfile.mkdtemp()) / 'despensa.csv'
                csv.write_text('﻿Nombre;Mueble o armario;Repisa;Categoría;Caducidad;Cantidad\r\n"Frijol; bayo";Alacena;1;Granos;01/2027;2\r\nCafé;Alacena;2;"Bebidas ""calientes""";;1\r\n', encoding='utf-8')
                ctx, pg, errs = await abrir(b, pagina, '02-despensa')
                await a_importar(pg); await pg.set_input_files('#arch', str(csv)); await pg.wait_for_timeout(800); await pg.click('#hacerImp'); await pg.wait_for_timeout(400)
                t = await tabla_exportar(pg)
                chk(f'{pagina} · CSV con punto y coma, BOM y comillas', len(t) == 3 and t[1][1] == 'Frijol; bayo' and t[2][t[0].index('Categoría')] == 'Bebidas "calientes"' and not errs, str(t[:3]))
                await ctx.close()
            await b.close()
    finally:
        srv.terminate()
    print('RESULTADO', sum(ok), 'de', len(ok))

if __name__ == '__main__':
    asyncio.run(main())
