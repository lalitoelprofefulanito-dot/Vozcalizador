"""Genera el ícono de la versión de prueba (ejemplo.html): el mismo ícono con la etiqueta «PRUEBA», dentro de la zona segura.
Uso: python3 herramientas/icono_prueba.py   (necesita Pillow y la fuente DejaVu Sans Bold)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parent.parent
for n in (192, 512):
    im = Image.open(R / f'icono-{n}.png').convert('RGB'); d = ImageDraw.Draw(im); u = n / 512
    caja = (156*u, 372*u, 356*u, 426*u)
    d.rounded_rectangle(caja, radius=14*u, fill='#F9A825', outline='#ffffff', width=max(1, int(4*u)))
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(34*u))
    t = 'PRUEBA'; w = d.textlength(t, font=f)
    d.text(((caja[0]+caja[2]-w)/2, caja[1] + 9*u), t, font=f, fill='#1b1b1b')
    im.save(R / f'icono-prueba-{n}.png', optimize=True); print(f'icono-prueba-{n}.png')
