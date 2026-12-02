"""Genera los archivos de Excel de prueba para «Importar archivo» de Vozcalizador (carpeta ejemplos/importar/).
Cada archivo corresponde a una de las diez colecciones de ejemplo y además prueba una situación real de las hojas de cálculo:
fechas, números, fórmulas, varias hojas, celdas vacías o combinadas, textos especiales, filas de título, archivos grandes y errores.
Uso, desde la carpeta del repositorio: python3 herramientas/generar_excel_importar.py   (openpyxl; LibreOffice para las fórmulas)"""
import datetime as dt, pathlib, random, shutil, subprocess, tempfile
from openpyxl import Workbook
from openpyxl.styles import Font

SALIDA = pathlib.Path(__file__).resolve().parent.parent / 'ejemplos' / 'importar'
random.seed(7)

def libro(titulos, filas, hoja='Hoja1', negritas=True):
    wb = Workbook(); ws = wb.active; ws.title = hoja; ws.append(titulos)
    if negritas:
        for c in ws[1]: c.font = Font(bold=True)
    for f in filas: ws.append(f)
    return wb, ws

def guardar(wb, nombre):
    wb.save(SALIDA / nombre); print('listo', nombre)

def con_libreoffice(nombre):
    """Abre y vuelve a guardar el archivo con LibreOffice: así las fórmulas quedan con su resultado guardado, como en Excel."""
    tmp = pathlib.Path(tempfile.mkdtemp())
    subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', str(tmp), str(SALIDA / nombre)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    shutil.move(str(tmp / nombre), str(SALIDA / nombre))

def main():
    if SALIDA.exists(): shutil.rmtree(SALIDA)
    SALIDA.mkdir(parents=True)

    # 01 · Despensa: encabezados iguales a los de la colección, fechas de caducidad de verdad (celdas de fecha) y cantidades numéricas.
    hoy = dt.date(2026, 12, 2)
    prod = [('Arroz', 'Granos'), ('Frijol bayo', 'Granos'), ('Lentejas', 'Granos'), ('Atún en agua', 'Enlatados'), ('Sardinas', 'Enlatados'),
            ('Chiles en vinagre', 'Enlatados'), ('Aceite de canola', 'Aceites'), ('Café de olla', 'Bebidas'), ('Té de manzanilla', 'Bebidas'),
            ('Galletas Marías', 'Botanas'), ('Avena', 'Cereales'), ('Harina de maíz', 'Harinas'), ('Azúcar morena', 'Endulzantes'),
            ('Sal de mar', 'Condimentos'), ('Puré de tomate', 'Enlatados')]
    wb, ws = libro(['Nombre', 'Mueble o armario', 'Repisa', 'Categoría', 'Caducidad', 'Cantidad'],
                   [[n, random.choice(['Alacena', 'Despensero']), random.randint(1, 4), cat, hoy + dt.timedelta(days=30 * (i + 2)), random.randint(1, 6)]
                    for i, (n, cat) in enumerate(prod)])
    for c in ws['E'][1:]: c.number_format = 'DD/MM/YYYY'
    guardar(wb, '01-despensa-fechas-y-cantidades.xlsx')

    # 02 · Ropa: encabezados con otras palabras (como los escribe la gente) que hay que emparejar.
    ropa = [['Chamarra de mezclilla', 'Clóset', 'Cajón 1', 'M', 'Otoño', 'Azul', 'Ana'], ['Suéter gris', 'Clóset', 'Cajón 2', 'G', 'Invierno', 'Gris', 'Luis'],
            ['Playera blanca', 'Cómoda', 'Cajón 1', 'CH', 'Verano', 'Blanco', 'Ana'], ['Pants deportivo', 'Cómoda', 'Cajón 3', 'M', 'Todo el año', 'Negro', 'Luis'],
            ['Bufanda tejida', 'Clóset', 'Cajón 4', 'Unitalla', 'Invierno', 'Rojo', 'Ana'], ['Vestido de flores', 'Clóset', 'Gancho', 'M', 'Primavera', 'Amarillo', 'Ana'],
            ['Tenis blancos', 'Zapatera', 'Repisa 1', '25', 'Todo el año', 'Blanco', 'Luis'], ['Botas de lluvia', 'Zapatera', 'Repisa 2', '24', 'Otoño', 'Verde', 'Ana']]
    wb, ws = libro(['Prenda', 'Mueble', 'Cajón', 'Talla', 'Temporada', 'Color', 'Dueño'], ropa)
    guardar(wb, '02-ropa-encabezados-distintos.xlsx')

    # 03 · Herramientas: tres hojas; la que se debe leer es la primera aunque se haya creado al último.
    wb = Workbook(); notas = wb.active; notas.title = 'Notas'; notas.append(['Esta hoja no se importa']); notas.append(['Solo explica el archivo'])
    resumen = wb.create_sheet('Resumen'); resumen.append(['Total', 10])
    inv = wb.create_sheet('Inventario', 0)
    inv.append(['Nombre', 'Mueble o armario', 'Cajón', 'Categoría', 'Estado', 'Medidas', 'Notas'])
    for f in [['Martillo de uña', 'Caja de herramientas', 1, 'Golpe', 'Bueno', '16 oz', ''], ['Desarmador de cruz', 'Caja de herramientas', 1, 'Desarmadores', 'Bueno', '#2', ''],
              ['Desarmador plano', 'Caja de herramientas', 1, 'Desarmadores', 'Gastado', '1/4"', 'Punta doblada'], ['Pinzas de electricista', 'Caja de herramientas', 2, 'Pinzas', 'Bueno', '8"', ''],
              ['Llave perica', 'Caja de herramientas', 2, 'Llaves', 'Bueno', '10"', ''], ['Flexómetro', 'Cajón de la cocina', 1, 'Medición', 'Bueno', '5 m', ''],
              ['Taladro', 'Repisa del patio', 1, 'Eléctricas', 'Bueno', '', 'Con estuche'], ['Brocas para concreto', 'Repisa del patio', 2, 'Eléctricas', 'Incompleto', '1/4 a 1/2', 'Falta la de 3/8'],
              ['Nivel de burbuja', 'Repisa del patio', 2, 'Medición', 'Bueno', '60 cm', ''], ['Segueta', 'Caja de herramientas', 3, 'Corte', 'Bueno', '12"', '']]:
        inv.append(f)
    guardar(wb, '03-herramientas-varias-hojas.xlsx')

    # 04 · Botiquín: filas vacías, celdas vacías, una fila sin nombre (no se importa) y una columna sin título en medio.
    wb, ws = libro(['Nombre', 'Mueble o armario', '', 'Contenedor', 'Categoría', 'Caducidad', 'Cantidad'], [])
    for f in [['Paracetamol 500 mg', 'Baño', 'x', 'Caja azul', 'Analgésicos', '05/2027', '2 cajas'], [], ['Gasas estériles', 'Baño', '', 'Caja azul', 'Curación', '', '10'],
              [None, 'Baño', '', 'Caja roja', 'Curación', '', '3'], ['Termómetro digital', '', '', '', 'Equipo', '', '1'], [], [],
              ['Alcohol 70 %', 'Cocina', '', 'Repisa alta', 'Curación', '12/2027', '1 litro'], ['Curitas', 'Baño', '', 'Caja roja', 'Curación', '', ''],
              ['Suero oral', 'Cocina', '', 'Repisa alta', 'Hidratación', '03/2027', '4 sobres']]:
        ws.append(f)
    guardar(wb, '04-botiquin-celdas-y-filas-vacias.xlsx')

    # 05 · Documentos: acentos, ñ, comillas, comas, saltos de línea dentro de la celda, emojis, espacios de sobra y textos largos.
    largo = 'Contrato de arrendamiento con anexos, firmado ante notario; incluye inventario del departamento, reglamento del edificio y recibos de depósito. ' * 3
    wb, ws = libro(['Nombre', 'Archivero', 'Carpeta', 'Categoría', 'Fecha del documento', 'Notas'], [
        ['Acta de nacimiento de Iñaki', 'Archivero café', 'Carpeta «Familia»', 'Identidad', '14/02/2015', 'Original y 2 copias'],
        ['  Escrituras de la casa  ', 'Archivero café', 'Carpeta "Casa"', 'Propiedad', '2009', 'Notaría 23, Lic. Peña'],
        ['Póliza de seguro 📄', 'Archivero gris', 'Seguros', 'Seguros', '01/06/2026', 'Vence en junio\nRenovar con el agente'],
        ['Contrato de arrendamiento', 'Archivero gris', 'Casa', 'Propiedad', '2024', largo.strip()],
        ['Recibos de luz, agua y gas', 'Archivero gris', 'Pagos', 'Servicios', '2026', 'Enero a noviembre'],
        ['Cartilla de vacunación', 'Archivero café', 'Familia', 'Salud', '', 'Niñas y niños']])
    guardar(wb, '05-documentos-textos-especiales.xlsx')

    # 06 · Cables: fórmulas (con su resultado guardado), verdadero/falso, números con decimales y claves con ceros a la izquierda.
    wb, ws = libro(['Nombre', 'Cajón', 'Contenedor', 'Categoría', 'Estado', 'Dueño o persona', 'Notas'], [])
    filas = [['Cargador USB-C', 1, 'Bolsa negra', 'Cargadores', True, 'Ana'], ['Cable HDMI', 1, 'Bolsa negra', 'Cables', True, 'Casa'],
             ['Audífonos', 2, 'Caja de zapatos', 'Audio', False, 'Luis'], ['Control remoto', 2, 'Caja de zapatos', 'Controles', True, 'Casa'],
             ['Extensión eléctrica', 3, 'Canasta', 'Cables', True, 'Casa'], ['Batería externa', 3, 'Canasta', 'Cargadores', False, 'Ana']]
    for i, f in enumerate(filas, start=2):
        ws.append(f + [None]); ws[f'G{i}'] = f'="Clave "&TEXT({i - 1}*7,"0000")&" · "&ROUND({i}*1.25,2)&" m"'
    ws.append(['Adaptador', '0012', 'Canasta', 'Adaptadores', True, 'Casa', 0.1 + 0.2])
    guardar(wb, '06-cables-formulas-y-numeros.xlsx'); con_libreoffice('06-cables-formulas-y-numeros.xlsx')

    # 07 · Mudanza: celdas combinadas (la habitación y la caja se escriben una vez por grupo, como se hace a mano).
    wb, ws = libro(['Nombre', 'Habitación o área', 'Caja', 'Destino', 'Notas', 'Cuidado al mover'], [])
    datos = [['Vajilla', 'Cocina', 'Caja 1', 'Conservar', '', 'Frágil'], ['Vasos', None, None, 'Conservar', '', 'Frágil'], ['Sartenes', None, 'Caja 2', 'Conservar', '', ''],
             ['Libros', 'Estudio', 'Caja 3', 'Conservar', '', 'Pesado'], ['Lámpara', None, 'Caja 4', 'Donar', '', 'Frágil'], ['Cobijas', 'Recámara', 'Caja 5', 'Conservar', '', ''],
             ['Ropa de invierno', None, None, 'Conservar', '', '']]
    for f in datos: ws.append(f)
    ws.merge_cells('B2:B4'); ws.merge_cells('C2:C3'); ws.merge_cells('B5:B6'); ws.merge_cells('B7:B8'); ws.merge_cells('C7:C8')
    guardar(wb, '07-mudanza-celdas-combinadas.xlsx')

    # 08 · Almacén: 1,000 filas con tres niveles de lugar (para medir que importe completo y rápido).
    cats = ['Empaque', 'Ferretería', 'Limpieza', 'Papelería', 'Seguridad']
    wb, ws = libro(['Nombre', 'Pasillo', 'Estante', 'Repisa', 'Categoría', 'Cantidad', 'Existencia mínima'],
                   [[f'Artículo {i:04d} {random.choice(cats).lower()}', random.choice('ABCDE'), random.randint(1, 8), random.randint(1, 5), random.choice(cats),
                     random.randint(0, 500), random.randint(5, 50)] for i in range(1, 1001)])
    guardar(wb, '08-almacen-1000-filas.xlsx')

    # 09 · Tiendita: precios con formato de moneda, decimales y una columna que no existe en la colección (no se importa).
    wb, ws = libro(['Nombre', 'Sección', 'Repisa', 'Categoría', 'Disponibilidad', 'Precio de venta', 'Cantidad', 'Proveedor'], [
        ['Refresco 600 ml', 'Bebidas', 1, 'Refrescos', 'Hay', 22.5, 24, 'Distribuidora Norte'], ['Agua 1 L', 'Bebidas', 1, 'Aguas', 'Hay', 15, 30, 'Distribuidora Norte'],
        ['Papas chicas', 'Botanas', 2, 'Frituras', 'Poco', 18, 6, 'Botanas del Valle'], ['Chicles', 'Caja', 1, 'Dulces', 'Agotado', 1.5, 0, 'Dulcería Centro'],
        ['Pan dulce', 'Panadería', 3, 'Pan', 'Hay', 12.75, 15, 'Panadería Lupita'], ['Jabón de barra', 'Limpieza', 2, 'Higiene', 'Hay', 19.9, 8, 'Mayoreo Sur']])
    for c in ws['F'][1:]: c.number_format = '"$"#,##0.00'
    guardar(wb, '09-tiendita-precios-con-formato.xlsx')

    # 10 · Plantas: el archivo empieza con un título y una fila vacía; los encabezados están en la tercera fila (muy común).
    wb = Workbook(); ws = wb.active; ws.title = 'Plantas'
    ws.append(['Inventario del jardín · diciembre 2026']); ws.append([])
    ws.append(['Nombre', 'Zona', 'Contenedor', 'Categoría', 'Temporada', 'Fecha de siembra', 'Riego'])
    for f in [['Albahaca', 'Patio', 'Maceta 1', 'Aromáticas', 'Primavera', '10/03/2026', 'Diario'], ['Romero', 'Patio', 'Maceta 2', 'Aromáticas', 'Todo el año', '02/02/2026', 'Cada 3 días'],
              ['Jitomate', 'Huerto', 'Cama 1', 'Hortalizas', 'Primavera', '15/03/2026', 'Diario'], ['Semillas de calabaza', 'Bodega', 'Frasco 1', 'Semillas', 'Verano', '', '—'],
              ['Sábila', 'Ventana', 'Maceta 3', 'Suculentas', 'Todo el año', '2025', 'Cada semana']]:
        ws.append(f)
    guardar(wb, '10-plantas-titulo-arriba.xlsx')

    # 11 · Solo encabezados: debe avisar que falta al menos una fila de datos.
    wb, ws = libro(['Nombre', 'Mueble o armario', 'Repisa'], [])
    guardar(wb, '11-error-solo-encabezados.xlsx')

    # 12 · No es un Excel aunque termine en .xlsx: debe avisar sin trabarse.
    (SALIDA / '12-error-no-es-excel.xlsx').write_text('Esto es texto con nombre de Excel.', encoding='utf-8'); print('listo 12-error-no-es-excel.xlsx')

    # 13 · Excel antiguo (.xls): debe pedir guardarlo como .xlsx.
    (SALIDA / '13-error-excel-antiguo.xls').write_bytes(bytes.fromhex('D0CF11E0A1B11AE1') + b'\0' * 504); print('listo 13-error-excel-antiguo.xls')

if __name__ == '__main__':
    main()
