"""Prueba de Exportar en Vozcalizador (index.html y ejemplo.html): elegir columnas, etiquetas con folio (copias fijas y por
«Cantidad», sin celdas vacías), PDF con fotos (hoja de impresión que se quita al cerrar) y candados de la versión gratis.
Uso, desde la carpeta del repositorio: python3 herramientas/prueba_exportar.py   (Playwright + Chrome; ruta de Chrome en CHROME)"""
import asyncio, json, os, pathlib, subprocess, sys, tempfile, time
from playwright.async_api import async_playwright
RAIZ = pathlib.Path(__file__).resolve().parent.parent
B = 'http://localhost:8768/'
ok = []
def chk(n, c, extra=''):
    ok.append(bool(c)); print(('OK   ' if c else 'FALLA'), n, '' if c else extra)

# Colección de prueba: sale del respaldo de ejemplo «Despensa» con tres objetos conocidos, y se restaura como lo haría una persona.
FOTO = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
def respaldo():
    d = json.load(open(RAIZ / 'ejemplos' / 'Vozcalizador-respaldo-ejemplo-02-despensa.json', encoding='utf-8'))
    c = d['datos']['colecciones'][0]; c['campos'] = ['Caducidad', 'Cantidad']
    base = {k: v for k, v in c['objetos'][0].items() if k not in ('campos', 'fotos', 'nombre', 'folio', 'id')}
    c['objetos'] = [dict(base, id='a1', folio=1, nombre='Arroz', campos={'Cantidad': '3', 'Caducidad': '03/2027'}, fotos=[]),
                    dict(base, id='a2', folio=2, nombre='Atún en lata', campos={'Cantidad': 'muchas'}, fotos=[]),
                    dict(base, id='a3', folio=3, nombre='Café', campos={}, fotos=[FOTO])]
    c['folioSig'] = 4; d['datos']['colecciones'] = [c]; d['datos']['pago'] = False; d['datos']['actual'] = c['id']
    f = pathlib.Path(tempfile.mkdtemp()) / 'despensa-prueba.json'; f.write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8'); return str(f)

async def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8768', '--directory', str(RAIZ)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            CH = os.environ.get('CHROME', '/usr/bin/google-chrome')
            for pagina in ['index.html', 'ejemplo.html']:
                c = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path=CH, viewport={'width': 390, 'height': 780}, accept_downloads=True)
                pg = await c.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.goto(B + pagina); await pg.wait_for_timeout(1500)
                await pg.set_input_files('#archivoResp', respaldo()); await pg.wait_for_timeout(500)
                if await pg.locator('#sC').count(): await pg.click('#sC'); await pg.wait_for_timeout(800)
                await pg.click('[data-p=mas]'); await pg.wait_for_timeout(300); await pg.click('#cuerpo [data-p=exportar]'); await pg.wait_for_timeout(300)
                cols = await pg.locator('#cols input').count()
                chk(f'{pagina}: muestra una casilla por columna, todas marcadas', cols >= 5 and await pg.locator('#cols input:checked').count() == cols, str(cols))
                # Quitar la columna «Caducidad»: la vista previa ya no la trae.
                await pg.locator('#cols label', has_text='Caducidad').locator('input').uncheck(); await pg.wait_for_timeout(100)
                chk(f'{pagina}: quitar una columna la saca de la vista previa', 'Caducidad' not in await pg.inner_text('#vistaExp'))
                # No se puede dejar sin columnas.
                await pg.evaluate("document.querySelectorAll('#cols input').forEach(x=>{x.checked=false}); document.querySelector('#cols input').dispatchEvent(new Event('change',{bubbles:true}))")
                chk(f'{pagina}: siempre queda al menos una columna', await pg.locator('#cols input:checked').count() == 1)
                # Versión gratis: PDF y etiquetas piden la versión completa.
                await pg.locator('#fmt button', has_text='Etiquetas').click(); await pg.wait_for_timeout(150)
                chk(f'{pagina}: versión gratis, etiquetas con candado', await pg.locator('#tPago').count() == 1)
                await pg.click('#pSimular'); await pg.wait_for_timeout(400)   # «Simular compra»: abre la versión completa en el aparato
                await pg.locator('#fmt button', has_text='Etiquetas').click(); await pg.wait_for_timeout(150)
                v = await pg.inner_text('#vistaExp')
                chk(f'{pagina}: etiquetas, 1 por objeto por omisión', '3 etiquetas' in v, v[:80])
                await pg.fill('#copias', '2'); await pg.wait_for_timeout(100)
                chk(f'{pagina}: etiquetas, 2 copias de cada objeto', '6 etiquetas' in await pg.inner_text('#vistaExp'))
                await pg.check('#porCantidad'); await pg.wait_for_timeout(100)
                # Arroz 3 + Atún («muchas» no es número → 1) + Café (sin cantidad → 1) = 5
                chk(f'{pagina}: etiquetas según «Cantidad» (lo que no es número cuenta 1)', '5 etiquetas' in await pg.inner_text('#vistaExp'))
                filas = await pg.evaluate("Array.from(document.querySelectorAll('#vistaExp tr')).map(r=>Array.from(r.children).map(x=>x.textContent))")
                chk(f'{pagina}: etiquetas sin celdas vacías', all(all(x.strip() for x in f) for f in filas) and filas[0] == ['Folio', 'Nombre'], str(filas[:3]))
                async with pg.expect_download() as d:
                    await pg.click('#desc')
                dl = await d.value
                chk(f'{pagina}: descarga el Excel de etiquetas', dl.suggested_filename.endswith('etiquetas.xlsx'), dl.suggested_filename)
                # PDF con fotos: se arma la hoja de impresión con la foto y se quita al terminar.
                await pg.evaluate("window.__imp=0; window.print=()=>{window.__imp++; window.__hoja=document.getElementById('impresion').innerHTML; dispatchEvent(new Event('afterprint'))}; 0")
                await pg.locator('#fmt button', has_text='PDF').click(); await pg.wait_for_timeout(100)
                chk(f'{pagina}: PDF cambia el botón a «Guardar como PDF»', (await pg.inner_text('#desc')).strip() == 'Guardar como PDF')
                await pg.click('#desc'); await pg.wait_for_timeout(300)
                hoja = await pg.evaluate('window.__hoja || ""')
                chk(f'{pagina}: PDF abre la impresión con la tabla y la foto', await pg.evaluate('window.__imp') == 1 and '<img' in hoja and 'Café' in hoja, hoja[:120])
                chk(f'{pagina}: la hoja de impresión se quita al cerrar', await pg.locator('#impresion').count() == 0 and not await pg.evaluate("document.documentElement.classList.contains('imprimiendo')"))
                chk(f'{pagina}: sin errores de JavaScript', not errs, str(errs[:2]))
                await c.close()
    finally:
        srv.terminate()
    print('RESULTADO', sum(ok), 'de', len(ok))

if __name__ == "__main__":
    asyncio.run(main())
