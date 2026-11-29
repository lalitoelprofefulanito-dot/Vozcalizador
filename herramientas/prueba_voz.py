"""Prueba de «Manejar la app con la voz» (Voz Accesible 2.1) en Vozcalizador (Playwright + Chrome).
Uso, desde la carpeta del repositorio: python3 herramientas/prueba_voz.py
Micrófono simulado: cada start() «escucha» las frases pendientes de window.__frases (también si se vuelve a encender el mismo)."""
import asyncio, pathlib, subprocess, sys, time, os
from playwright.async_api import async_playwright
RAIZ = pathlib.Path(__file__).resolve().parent.parent
URL = 'http://localhost:8778/'
FAKE = """
window.__frases = [];
class FakeSR { start(){ this._fin = false; const fr = window.__frases.splice(0);
    setTimeout(()=>{ if (this._fin) return; this.onstart && this.onstart(); const res = []; let i = 0;
      const paso = () => { if (this._fin) return; if (i >= fr.length) { setTimeout(()=>this._end(), 150); return; }
        res.push({0:{transcript: fr[i]}, isFinal:true, length:1}); this.onresult && this.onresult({resultIndex: res.length-1, results: res}); i++; setTimeout(paso, 250); };
      setTimeout(paso, 150); }, 40); }
  _end(){ if (this._fin) return; this._fin = true; this.onend && this.onend(); }
  stop(){ this._end(); } abort(){ this._end(); } }
window.webkitSpeechRecognition = FakeSR; window.SpeechRecognition = FakeSR;
"""
ok = []
def chk(n, c, extra=''):
    ok.append(bool(c)); print(('OK   ' if c else 'FALLA'), n, '' if c else extra)

async def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8778', '--directory', str(RAIZ)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox'])
            for pagina in ['ejemplo.html', 'index.html']:
                ctx = await b.new_context(viewport={'width': 390, 'height': 780}, is_mobile=True)
                await ctx.add_init_script(FAKE); pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                async def di(*f, esp=1000): await pg.evaluate('f => window.__frases.push(...f)', list(f)); await pg.wait_for_timeout(esp)
                await pg.goto(URL + pagina); await pg.wait_for_timeout(700)
                chk(f'{pagina}: sin encenderlo no aparece el micrófono flotante', await pg.locator('#va-mic').count() == 0)
                if pagina == 'index.html':   # teléfono nuevo: se enciende desde la bienvenida y se crea la colección hablando
                    await pg.click('#accVozIni'); await pg.wait_for_timeout(400)
                    chk(f'{pagina}: la bienvenida enciende el control por voz', await pg.locator('#va-mic.on').count() == 1)
                    await di('escribe Herramientas en nombre de la colección'); await di('toca crear colección', esp=1200)
                    chk(f'{pagina}: la primera colección se crea hablando', await pg.locator('#accVozIni').count() == 0 and await pg.locator('#nomCol').count() == 0)
                    await di('apaga el micrófono', esp=500)
                else:
                    await pg.click('#cargarEjemplos'); await pg.wait_for_timeout(800)
                await pg.click('[data-p=mas]'); await pg.wait_for_timeout(200); await pg.get_by_text('Ajustes y plan').first.click(); await pg.wait_for_selector('#accVoz')
                await pg.click('#accVoz'); await pg.wait_for_timeout(400)
                chk(f'{pagina}: Ajustes › Accesibilidad enciende el control por voz', await pg.locator('#va-mic.on').count() == 1 and await pg.inner_text('#accVoz') == 'Encendido')
                mic = await pg.locator('#va-mic').bounding_box(); tabs = await pg.locator('#pestanas').bounding_box()
                chk(f'{pagina}: el micrófono no tapa las pestañas de abajo', mic['y'] + mic['height'] <= tabs['y'] + 1 or mic['y'] >= tabs['y'] + tabs['height'] - 1, f'{mic} {tabs}')
                if pagina == 'index.html':
                    await di('pon el micrófono arriba a la izquierda'); cls = await pg.locator('#va-mic').get_attribute('class')
                    chk(f'{pagina}: el lugar del micrófono se cambia por voz', 'va-arr' in cls and 'va-izq' in cls, cls)
                    await di('micrófono grande'); chk(f'{pagina}: «micrófono grande»', 'va-g' in await pg.locator('#va-mic').get_attribute('class') and await pg.is_checked('#accTam'))
                    await pg.goto(URL + pagina); await pg.wait_for_timeout(700)
                    chk(f'{pagina}: al volver a abrir se enciende solo, en su lugar', await pg.locator('#va-mic.on.va-arr.va-izq.va-g').count() == 1)
                    await di('apaga el micrófono'); chk(f'{pagina}: «apaga el micrófono» lo apaga y lo recuerda', await pg.locator('#va-mic.on').count() == 0)
                else:
                    await di('abre ubicar', esp=1200)
                    chk(f'{pagina}: «abre ubicar» cambia de pestaña', await pg.locator('#dictado').count() == 1)
                    nombre = await pg.evaluate("(()=>{const r=JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>/vozcalizador/i.test(k)&&!/accesibilidad/.test(k)))||'{}');const c=(r.colecciones||[]).find(x=>x.id===r.actual)||(r.colecciones||[])[0];return c&&c.objetos[0]?c.objetos[0].nombre:''})()")
                    await di('toca el micrófono', esp=500)
                    chk(f'{pagina}: «toca el micrófono» enciende el dictado de la app y el control por voz espera', await pg.locator('#mic.activo').count() == 1 and await pg.evaluate('VozAccesible.pausado'))
                    await pg.evaluate('f => window.__frases.push(...f)', [nombre or 'algo', 'terminar dictado']); await pg.wait_for_timeout(2200)
                    v = await pg.input_value('#dictado')
                    chk(f'{pagina}: «terminar dictado» apaga el dictado y no queda escrito', 'terminar' not in v.lower() and (nombre or 'algo') in v and await pg.locator('#mic.activo').count() == 0, repr(v))
                    await pg.wait_for_timeout(500)
                    chk(f'{pagina}: al terminar ese dictado vuelve el control por voz', await pg.locator('#va-mic.on').count() == 1)
                    await di('elige en el orden en que lo dije', esp=600); await di('toca identificar', esp=1000)
                    chk(f'{pagina}: «toca identificar» muestra dónde va', await pg.locator('#res .res').count() >= 1, (await pg.inner_text('#res'))[:120])
                chk(f'{pagina}: sin errores de JavaScript', not errs, str(errs[:3]))
                await ctx.close()
            await b.close()
    finally:
        srv.terminate()
    print('RESULTADO', sum(ok), 'de', len(ok))

asyncio.run(main())
