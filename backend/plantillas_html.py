# Plantillas HTML para los 24 formatos de contratación pública
# Diseño exacto basado en el documento Word original

from typing import Dict, Any, List, Optional
from datetime import datetime

def formato_fecha(fecha_str: str) -> str:
    """Convierte fecha ISO a formato legible en español"""
    try:
        if not fecha_str:
            return ""
        fecha = datetime.fromisoformat(fecha_str.replace('Z', '+00:00'))
        meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 
                 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
        dias = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
        dia_semana = dias[fecha.weekday()]
        return f"{dia_semana}, {fecha.day} de {meses[fecha.month-1]} de {fecha.year}"
    except:
        return fecha_str

def formato_fecha_corta(fecha_str: str) -> str:
    """Convierte fecha ISO a formato corto"""
    try:
        if not fecha_str:
            return ""
        fecha = datetime.fromisoformat(fecha_str.replace('Z', '+00:00'))
        meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 
                 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
        return f"{fecha.day} de {meses[fecha.month-1]} de {fecha.year}"
    except:
        return fecha_str

def formato_moneda(valor: float) -> str:
    """Formatea valor como moneda colombiana"""
    if not valor:
        return "$0"
    return f"${valor:,.0f}".replace(',', '.')

def numero_a_letras(numero: float) -> str:
    """Convierte número a letras"""
    unidades = ['', 'UN', 'DOS', 'TRES', 'CUATRO', 'CINCO', 'SEIS', 'SIETE', 'OCHO', 'NUEVE']
    decenas = ['', 'DIEZ', 'VEINTE', 'TREINTA', 'CUARENTA', 'CINCUENTA', 'SESENTA', 'SETENTA', 'OCHENTA', 'NOVENTA']
    centenas = ['', 'CIENTO', 'DOSCIENTOS', 'TRESCIENTOS', 'CUATROCIENTOS', 'QUINIENTOS', 'SEISCIENTOS', 'SETECIENTOS', 'OCHOCIENTOS', 'NOVECIENTOS']
    
    def convertir_centenas(n):
        if n == 0: return ''
        if n == 100: return 'CIEN'
        c, d, u = n // 100, (n % 100) // 10, n % 10
        resultado = centenas[c] + ' ' if c else ''
        if d == 1 and u > 0:
            especiales = ['ONCE', 'DOCE', 'TRECE', 'CATORCE', 'QUINCE', 'DIECISÉIS', 'DIECISIETE', 'DIECIOCHO', 'DIECINUEVE']
            return resultado + especiales[u-1]
        elif d == 2 and u > 0:
            return resultado + 'VEINTI' + unidades[u]
        else:
            if d: resultado += decenas[d] + (' Y ' if u else '')
            if u: resultado += unidades[u]
        return resultado.strip()
    
    n = int(numero)
    if n == 0: return 'CERO PESOS M/CTE'
    
    resultado = ''
    millones = n // 1000000
    miles = (n % 1000000) // 1000
    resto = n % 1000
    
    if millones:
        resultado += ('UN MILLÓN ' if millones == 1 else f'{convertir_centenas(millones)} MILLONES ')
    if miles:
        resultado += ('MIL ' if miles == 1 else f'{convertir_centenas(miles)} MIL ')
    if resto:
        resultado += convertir_centenas(resto)
    
    return resultado.strip() + ' PESOS M/CTE'

CSS_ESTILOS = '''
<style>
@media print {
    body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .no-print { display: none !important; }
    .page-break { page-break-before: always; }
}

@page {
    size: letter;
    margin: 30mm 15mm 20mm 15mm;
    
    @top-center {
        content: element(encabezado-running);
    }
    
    @bottom-center {
        content: "Página " counter(page) " de " counter(pages);
        font-family: 'Times New Roman', Times, serif;
        font-size: 9pt;
        color: #333;
    }
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: 'Times New Roman', Times, serif;
    font-size: 11pt;
    line-height: 1.4;
    color: #000;
    background: #fff;
    max-width: 216mm;
    margin: 0 auto;
}

/* Encabezado único que se repite en TODAS las páginas */
.encabezado-running {
    position: running(encabezado-running);
    text-align: center;
    padding: 5px 0 8px 0;
    border-bottom: 2px solid #000;
    background: #fff;
}

.encabezado-running .header-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
}

.encabezado-running .logo {
    max-height: 55px;
    max-width: 70px;
    flex-shrink: 0;
}

.encabezado-running .header-center {
    flex: 1;
    text-align: center;
}

.encabezado-running h1 {
    font-size: 10pt;
    font-weight: bold;
    text-transform: uppercase;
    margin: 2px 0;
}

.encabezado-running .entidad-info {
    font-size: 8pt;
    margin: 2px 0;
}

.encabezado-running h2 {
    font-size: 11pt;
    font-weight: bold;
    text-transform: uppercase;
    margin: 5px 0 2px 0;
    padding: 3px 8px;
    background: #f0f0f0;
    border: 1px solid #ccc;
    display: inline-block;
}

.encabezado-running .proceso-num {
    font-size: 9pt;
    font-weight: bold;
}

/* Título del documento (para contenido principal) */
.titulo-documento {
    text-align: center;
    font-weight: bold;
    font-size: 12pt;
    text-transform: uppercase;
    margin: 15px 0;
    padding: 8px;
    background: #f0f0f0;
    border: 1px solid #000;
}

.encabezado h1 {
    font-size: 12pt;
    font-weight: bold;
    text-transform: uppercase;
    margin: 5px 0;
}

.encabezado h2 {
    font-size: 13pt;
    font-weight: bold;
    text-transform: uppercase;
    margin: 8px 0;
}

.encabezado .entidad-info {
    font-size: 9pt;
}

.titulo-documento {
    text-align: center;
    font-weight: bold;
    font-size: 12pt;
    text-transform: uppercase;
    margin: 15px 0;
    padding: 8px;
    background: #f0f0f0;
    border: 1px solid #000;
}

.subtitulo {
    font-weight: bold;
    font-size: 11pt;
    margin: 12px 0 8px 0;
    text-transform: uppercase;
}

.seccion {
    margin: 12px 0;
}

.seccion-titulo {
    font-weight: bold;
    text-transform: uppercase;
    margin-bottom: 8px;
    font-size: 10pt;
}

p, .parrafo {
    text-align: justify;
    margin: 8px 0;
    text-indent: 0;
}

.tabla {
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0;
    font-size: 9pt;
}

.tabla th, .tabla td {
    border: 1px solid #000;
    padding: 6px;
    text-align: left;
    vertical-align: top;
}

.tabla th {
    background: #e0e0e0;
    font-weight: bold;
    text-transform: uppercase;
}

.tabla-info {
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0;
}

.tabla-info td {
    padding: 4px 8px;
    vertical-align: top;
}

.tabla-info .label {
    font-weight: bold;
    width: 35%;
}

.lista {
    margin: 8px 0 8px 25px;
}

.lista li {
    margin: 4px 0;
    text-align: justify;
}

.lista-numerada {
    list-style-type: decimal;
}

.lista-viñetas {
    list-style-type: disc;
}

.firmas {
    margin-top: 40px;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
}

.firma {
    width: 45%;
    text-align: center;
    margin-top: 25px;
}

.firma-unica {
    width: 100%;
    text-align: center;
    margin-top: 35px;
}

.firma .linea {
    border-top: 1px solid #000;
    width: 220px;
    margin: 40px auto 5px auto;
}

.firma .nombre {
    font-weight: bold;
    text-transform: uppercase;
    font-size: 10pt;
}

.firma .cedula {
    font-size: 9pt;
}

.firma .cargo {
    font-size: 9pt;
}

.firma .entidad {
    font-size: 9pt;
}

.firma-imagen {
    max-height: 50px;
    margin-bottom: 5px;
}

.considerando {
    margin: 12px 0;
}

.considerando p {
    margin: 8px 0;
    text-indent: 15px;
}

.articulo {
    margin: 12px 0;
}

.articulo-titulo {
    font-weight: bold;
    text-transform: uppercase;
}

.clausula {
    margin: 15px 0;
}

.clausula-titulo {
    font-weight: bold;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.lugar-fecha {
    text-align: right;
    margin: 15px 0;
    font-style: italic;
}

.nota {
    font-size: 9pt;
    font-style: italic;
    margin: 8px 0;
    padding: 8px;
    background: #f9f9f9;
    border-left: 3px solid #666;
}

.resaltado {
    font-weight: bold;
}

.centrado {
    text-align: center;
}

.derecha {
    text-align: right;
}

.mayusculas {
    text-transform: uppercase;
}

.total-fila {
    font-weight: bold;
    background: #f0f0f0;
}

.proceso-info {
    background: #f5f5f5;
    padding: 10px;
    margin: 10px 0;
    border: 1px solid #ddd;
}

.proceso-info table {
    width: 100%;
    font-size: 9pt;
}

.proceso-info td {
    padding: 3px 5px;
}

.proceso-info .label {
    font-weight: bold;
    width: 30%;
}
</style>
'''

def generar_encabezado(entidad: Dict, numero_proceso: str, titulo_formato: str, logo_entidad: str = None) -> str:
    logo_html = f'<img src="{logo_entidad}" class="logo" alt="Logo">' if logo_entidad else ''
    
    return f'''
    <!-- Encabezado running que se repite en cada página -->
    <div class="encabezado-running">
        <div class="logo-container">
            {logo_html}
            <div>
                <h1>{entidad.get('nombre', '')}</h1>
                <h2>{titulo_formato}</h2>
                <div class="entidad-info">No. {numero_proceso}</div>
            </div>
            {logo_html}
        </div>
    </div>
    
    <!-- Encabezado principal de la primera página -->
    <div class="encabezado">
        <div class="logo-container">
            {logo_html}
            <div>
                <h1>{entidad.get('nombre', '')}</h1>
                <div class="entidad-info">NIT: {entidad.get('nit', '')}</div>
                <div class="entidad-info">{entidad.get('municipio', '')} - {entidad.get('direccion', '')}</div>
            </div>
            {logo_html}
        </div>
    </div>
    <div class="titulo-documento">{titulo_formato}<br>No. {numero_proceso}</div>
    '''

def generar_firmas_dobles(rector: Dict, contratista: Dict, entidad: Dict, firma_rector: str = None) -> str:
    firma_img = f'<img src="{firma_rector}" class="firma-imagen" alt="Firma">' if firma_rector else ''
    
    # Determinar nombre del contratista
    if contratista:
        if contratista.get('razon_social'):
            nombre_contratista = contratista.get('representante_legal_nombre', '')
            cedula_contratista = contratista.get('representante_legal_cedula', '')
            empresa = contratista.get('razon_social', '')
            nit = contratista.get('identificacion', '')
        else:
            nombre_contratista = f"{contratista.get('nombres', '')} {contratista.get('apellidos', '')}"
            cedula_contratista = contratista.get('cedula', '')
            empresa = ''
            nit = ''
    else:
        nombre_contratista = '[CONTRATISTA]'
        cedula_contratista = '[CÉDULA]'
        empresa = ''
        nit = ''
    
    return f'''
    <div class="firmas">
        <div class="firma">
            <div class="linea"></div>
            {firma_img}
            <div class="nombre">{rector.get('nombre', '')}</div>
            <div class="cedula">C.C. {rector.get('cedula', '')}</div>
            <div class="cargo">Ordenador del Gasto</div>
            <div class="entidad">{entidad.get('nombre', '')}</div>
            <div class="entidad">NIT: {entidad.get('nit', '')}</div>
        </div>
        <div class="firma">
            <div class="linea"></div>
            <div class="nombre">{nombre_contratista}</div>
            <div class="cedula">C.C. {cedula_contratista}</div>
            <div class="cargo">Contratista</div>
            <div class="entidad">{empresa}</div>
            <div class="entidad">{f'NIT: {nit}' if nit else ''}</div>
        </div>
    </div>
    '''

def generar_firma_unica(rector: Dict, entidad: Dict, firma_rector: str = None) -> str:
    firma_img = f'<img src="{firma_rector}" class="firma-imagen" alt="Firma">' if firma_rector else ''
    
    return f'''
    <div class="firma-unica">
        <div class="linea" style="margin: 0 auto;"></div>
        {firma_img}
        <div class="nombre">{rector.get('nombre', '')}</div>
        <div class="cedula">C.C. {rector.get('cedula', '')}</div>
        <div class="cargo">Rector(a) - Ordenador del Gasto</div>
        <div class="entidad">{entidad.get('nombre', '')}</div>
    </div>
    '''

def generar_firma_contratista(contratista: Dict) -> str:
    if not contratista:
        return '''
        <div class="firma-unica">
            <div class="linea" style="margin: 0 auto;"></div>
            <div class="nombre">[NOMBRE CONTRATISTA]</div>
            <div class="cedula">C.C. [CÉDULA]</div>
            <div class="cargo">Contratista</div>
        </div>
        '''
    
    if contratista.get('razon_social'):
        nombre = contratista.get('representante_legal_nombre', '')
        cedula = contratista.get('representante_legal_cedula', '')
        empresa = contratista.get('razon_social', '')
    else:
        nombre = f"{contratista.get('nombres', '')} {contratista.get('apellidos', '')}"
        cedula = contratista.get('cedula', '')
        empresa = ''
    
    return f'''
    <div class="firma-unica">
        <div class="linea" style="margin: 0 auto;"></div>
        <div class="nombre">{nombre}</div>
        <div class="cedula">C.C. {cedula}</div>
        <div class="cargo">Contratista</div>
        <div class="entidad">{empresa}</div>
    </div>
    '''

def generar_tabla_items(items: List[Dict]) -> str:
    if not items:
        return '<p class="nota">No hay ítems registrados</p>'
    
    filas = ''
    total = 0
    for i, item in enumerate(items, 1):
        valor_total = item.get('valor_total', 0)
        total += valor_total
        filas += f'''
        <tr>
            <td style="text-align:center;">{i}</td>
            <td>{item.get('descripcion', '')}</td>
            <td style="text-align:center;">{item.get('cantidad', 0)}</td>
            <td style="text-align:center;">{item.get('unidad', '')}</td>
            <td style="text-align:right;">{formato_moneda(item.get('valor_unitario', 0))}</td>
            <td style="text-align:right;">{formato_moneda(valor_total)}</td>
        </tr>
        '''
    
    return f'''
    <table class="tabla">
        <thead>
            <tr>
                <th style="width:5%;">No.</th>
                <th style="width:40%;">Descripción</th>
                <th style="width:10%;">Cantidad</th>
                <th style="width:10%;">Unidad</th>
                <th style="width:15%;">V. Unitario</th>
                <th style="width:15%;">V. Total</th>
            </tr>
        </thead>
        <tbody>
            {filas}
            <tr class="total-fila">
                <td colspan="5" style="text-align:right;">TOTAL:</td>
                <td style="text-align:right;">{formato_moneda(total)}</td>
            </tr>
        </tbody>
    </table>
    '''

def generar_info_proceso(proceso: Dict, entidad: Dict) -> str:
    return f'''
    <div class="proceso-info">
        <table>
            <tr><td class="label">Proceso No.:</td><td>{proceso.get('numero_proceso', '')}</td></tr>
            <tr><td class="label">Entidad:</td><td>{entidad.get('nombre', '')}</td></tr>
            <tr><td class="label">NIT:</td><td>{entidad.get('nit', '')}</td></tr>
            <tr><td class="label">Objeto:</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
            <tr><td class="label">Valor:</td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
            <tr><td class="label">CDP/RCP:</td><td>No. {proceso.get('cdp_numero', '')}</td></tr>
        </table>
    </div>
    '''

# ==================== PLANTILLA 1: ESTUDIOS PREVIOS ====================
def plantilla_estudios_previos(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Estudios Previos - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ESTUDIOS PREVIOS', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <div class="seccion-titulo">1. DEFINICIÓN DE LA NECESIDAD</div>
            <p>La <strong>{entidad.get('nombre', '')}</strong>, identificada con NIT <strong>{entidad.get('nit', '')}</strong>, 
            ubicada en el municipio de <strong>{entidad.get('municipio', '')}</strong>, requiere contratar 
            <strong>{proceso.get('objeto_contrato', '')}</strong>, para garantizar la adecuada prestación del servicio 
            educativo, de conformidad con lo establecido en la Ley 715 de 2001 y el Decreto 4791 de 2008.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">2. DESCRIPCIÓN DEL OBJETO A CONTRATAR</div>
            <table class="tabla">
                <tr><th>Concepto</th><th>Detalle</th></tr>
                <tr><td>Entidad Contratante</td><td>{entidad.get('nombre', '')}</td></tr>
                <tr><td>NIT</td><td>{entidad.get('nit', '')}</td></tr>
                <tr><td>Objeto del Contrato</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td>Tipo de Contrato</td><td>{proceso.get('tipo_contrato', 'Suministro')}</td></tr>
                <tr><td>Valor Presupuestado</td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))})</td></tr>
                <tr><td>Plazo de Ejecución</td><td>{proceso.get('plazo_dias', 0)} días calendario</td></tr>
                <tr><td>CDP No.</td><td>{proceso.get('cdp_numero', '')}</td></tr>
                <tr><td>Rubro Presupuestal</td><td>{proceso.get('rubro_presupuestal', '')}</td></tr>
                <tr><td>Fuente de Recursos</td><td>{proceso.get('fuente_recursos', '')}</td></tr>
                <tr><td>Vigencia</td><td>{proceso.get('vigencia', '')}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">3. ESPECIFICACIONES TÉCNICAS</div>
            {generar_tabla_items(items)}
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">4. FUNDAMENTOS JURÍDICOS</div>
            <p>El presente proceso de contratación se fundamenta en:</p>
            <ul class="lista lista-viñetas">
                <li>Ley 715 de 2001 - Sistema General de Participaciones</li>
                <li>Decreto 4791 de 2008 - Fondos de Servicios Educativos</li>
                <li>Decreto 1075 de 2015 - Reglamentación del Sector Educación</li>
                <li>Acuerdo del Consejo Directivo que adopta el Manual de Contratación</li>
                <li>Reglamento Interno de Contratación de la Entidad</li>
            </ul>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">5. MODALIDAD DE SELECCIÓN</div>
            <p>Proceso de Selección para régimen especial de contratación para contratos de cuantía inferior a 20 SMMLV, 
            conforme al artículo 13 de la Ley 715 de 2001 y el Decreto 4791 de 2008.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">6. REQUISITOS HABILITANTES</div>
            <p>Los proponentes deberán presentar los siguientes documentos:</p>
            <ul class="lista lista-numerada">
                <li>Propuesta económica debidamente firmada</li>
                <li>Fotocopia del documento de identidad</li>
                <li>RUT actualizado</li>
                <li>Certificado de antecedentes fiscales (Contraloría General de la República)</li>
                <li>Certificado de antecedentes disciplinarios (Procuraduría General de la Nación)</li>
                <li>Certificado de antecedentes judiciales (Policía Nacional)</li>
                <li>Certificación bancaria vigente</li>
                <li>Certificado de existencia y representación legal (personas jurídicas)</li>
            </ul>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">7. CRITERIOS DE EVALUACIÓN Y SELECCIÓN</div>
            <table class="tabla">
                <tr><th>Criterio</th><th>Puntaje</th></tr>
                <tr><td>Precio más favorable</td><td>70 puntos</td></tr>
                <tr><td>Cumplimiento en documentación legal</td><td>20 puntos</td></tr>
                <tr><td>Garantía y respaldo por escrito</td><td>10 puntos</td></tr>
                <tr class="total-fila"><td>TOTAL</td><td>100 puntos</td></tr>
            </table>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_apertura', proceso.get('created_at', '')))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 2: RESOLUCIÓN DE APERTURA ====================
def plantilla_resolucion_apertura(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Resolución de Apertura - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'RESOLUCIÓN DE APERTURA', entidad.get('logo_entidad'))}
        
        <p class="centrado" style="margin-bottom:20px;">
            <strong>"Por medio de la cual se ordena la apertura del proceso de contratación No. {proceso.get('numero_proceso', '')}"</strong>
        </p>
        
        <p>El Rector de la <strong>{entidad.get('nombre', '')}</strong>, en uso de sus facultades legales y en especial las conferidas 
        por la Ley 715 de 2001, el Decreto 4791 de 2008 y el Decreto 1075 de 2015, y</p>
        
        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO:</div>
            <div class="considerando">
                <p>Que la {entidad.get('nombre', '')} es una institución educativa oficial que maneja recursos del Fondo de Servicios Educativos.</p>
                <p>Que de conformidad con la Ley 715 de 2001 y el Decreto 4791 de 2008, los Fondos de Servicios Educativos son cuentas contables 
                creadas como mecanismo de gestión presupuestal y de ejecución de los recursos de los establecimientos educativos estatales.</p>
                <p>Que existe la necesidad de <strong>{proceso.get('objeto_contrato', '')}</strong>.</p>
                <p>Que se cuenta con disponibilidad presupuestal según CDP No. <strong>{proceso.get('cdp_numero', '')}</strong>, 
                por valor de <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong>.</p>
                <p>Que el régimen de contratación aplicable es el establecido en el artículo 13 de la Ley 715 de 2001 y el Decreto 4791 de 2008.</p>
                <p>Que en mérito de lo expuesto,</p>
            </div>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">RESUELVE:</div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO PRIMERO:</span> Ordenar la apertura del proceso de contratación 
                No. <strong>{proceso.get('numero_proceso', '')}</strong> cuyo objeto es: <strong>{proceso.get('objeto_contrato', '')}</strong>.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO SEGUNDO:</span> El presupuesto oficial del proceso asciende a la suma de 
                <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong> ({numero_a_letras(proceso.get('valor_presupuestado', 0))}).</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO TERCERO:</span> El plazo de ejecución del contrato será de 
                <strong>{proceso.get('plazo_dias', 0)} días calendario</strong>, contados a partir de la suscripción del acta de inicio.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO CUARTO:</span> La fecha límite para presentación de propuestas será el 
                <strong>{formato_fecha(proceso.get('fecha_cierre', ''))}</strong>.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO QUINTO:</span> La presente resolución rige a partir de la fecha de su expedición.</p>
            </div>
        </div>
        
        <p style="margin-top:20px;">COMUNÍQUESE Y CÚMPLASE</p>
        
        <div class="lugar-fecha">
            Dado en {entidad.get('municipio', '')}, a los {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 3: INVITACIÓN PÚBLICA ====================
def plantilla_invitacion_publica(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Invitación Pública - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'AVISO DE CONVOCATORIA E INVITACIÓN PÚBLICA', entidad.get('logo_entidad'))}
        
        <p>La <strong>{entidad.get('nombre', '')}</strong>, invita a las personas naturales y jurídicas interesadas en participar 
        en el presente proceso de contratación:</p>
        
        <div class="seccion">
            <table class="tabla">
                <tr><th colspan="2">INFORMACIÓN DEL PROCESO</th></tr>
                <tr><td style="width:30%;"><strong>OBJETO:</strong></td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td><strong>MODALIDAD:</strong></td><td>Proceso de Selección para régimen especial de contratación (contratos inferiores a 20 SMMLV)</td></tr>
                <tr><td><strong>PRESUPUESTO OFICIAL:</strong></td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))})</td></tr>
                <tr><td><strong>CDP No.:</strong></td><td>{proceso.get('cdp_numero', '')}</td></tr>
                <tr><td><strong>PLAZO DE EJECUCIÓN:</strong></td><td>{proceso.get('plazo_dias', 0)} días calendario</td></tr>
                <tr><td><strong>FECHA DE APERTURA:</strong></td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td><strong>FECHA DE CIERRE:</strong></td><td>{formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">DATOS DE LA ENTIDAD CONTRATANTE</div>
            <table class="tabla">
                <tr><td style="width:30%;"><strong>Entidad:</strong></td><td>{entidad.get('nombre', '')}</td></tr>
                <tr><td><strong>NIT:</strong></td><td>{entidad.get('nit', '')}</td></tr>
                <tr><td><strong>Dirección:</strong></td><td>{entidad.get('direccion', '')}</td></tr>
                <tr><td><strong>Municipio:</strong></td><td>{entidad.get('municipio', '')}</td></tr>
                <tr><td><strong>Teléfono:</strong></td><td>{entidad.get('telefono', '')}</td></tr>
                <tr><td><strong>Correo:</strong></td><td>{entidad.get('correo', '')}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">ESPECIFICACIONES TÉCNICAS</div>
            {generar_tabla_items(items)}
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">REQUISITOS HABILITANTES</div>
            <ul class="lista lista-numerada">
                <li>Ser persona natural o jurídica legalmente constituida</li>
                <li>No estar incurso en inhabilidades e incompatibilidades para contratar con el Estado</li>
                <li>Estar inscrito en el RUT</li>
                <li>Contar con capacidad jurídica para contratar</li>
            </ul>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">DOCUMENTOS DE LA PROPUESTA</div>
            <ul class="lista lista-numerada">
                <li>Carta de presentación de la propuesta firmada</li>
                <li>Fotocopia del documento de identidad del proponente</li>
                <li>RUT actualizado</li>
                <li>Certificado de antecedentes fiscales (Contraloría)</li>
                <li>Certificado de antecedentes disciplinarios (Procuraduría)</li>
                <li>Certificado de antecedentes judiciales (Policía)</li>
                <li>Propuesta económica en sobre cerrado</li>
                <li>Certificación bancaria vigente</li>
                <li>Certificado de existencia y representación legal (personas jurídicas)</li>
            </ul>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">CRITERIOS DE EVALUACIÓN</div>
            <table class="tabla">
                <tr><th>Criterio</th><th>Puntaje</th></tr>
                <tr><td>Precio más favorable</td><td>70 puntos</td></tr>
                <tr><td>Cumplimiento documentación</td><td>20 puntos</td></tr>
                <tr><td>Garantía ofrecida</td><td>10 puntos</td></tr>
                <tr class="total-fila"><td>TOTAL</td><td>100 puntos</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">CRONOGRAMA DEL PROCESO</div>
            <table class="tabla">
                <tr><th>Actividad</th><th>Fecha</th></tr>
                <tr><td>Publicación invitación</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>Recepción de propuestas</td><td>Hasta {formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td>Evaluación de propuestas</td><td>Dentro de los 3 días siguientes al cierre</td></tr>
                <tr><td>Publicación evaluación</td><td>Dentro de los 5 días siguientes al cierre</td></tr>
                <tr><td>Adjudicación</td><td>Dentro de los 8 días siguientes al cierre</td></tr>
            </table>
        </div>
        
        <p style="margin-top:15px;"><strong>LUGAR DE ENTREGA DE PROPUESTAS:</strong> Secretaría de la {entidad.get('nombre', '')}, 
        ubicada en {entidad.get('direccion', '')}, {entidad.get('municipio', '')}.</p>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 4: ACTA DE APERTURA DEL PROCESO ====================
def plantilla_acta_apertura(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta de Apertura - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE APERTURA DEL PROCESO DE CONTRATACIÓN', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <table class="tabla">
                <tr><td style="width:25%;"><strong>PROCESO No.:</strong></td><td>{proceso.get('numero_proceso', '')}</td></tr>
                <tr><td><strong>OBJETO:</strong></td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td><strong>FECHA:</strong></td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td><strong>HORA:</strong></td><td>8:00 a.m.</td></tr>
                <tr><td><strong>LUGAR:</strong></td><td>Instalaciones de la {entidad.get('nombre', '')}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <p>En las instalaciones de la <strong>{entidad.get('nombre', '')}</strong>, ubicada en {entidad.get('direccion', '')}, 
            municipio de {entidad.get('municipio', '')}, siendo las 8:00 a.m. del día {formato_fecha(proceso.get('fecha_apertura', ''))}, 
            se reunió el ordenador del gasto con el fin de dar apertura formal al proceso de contratación de la referencia.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">DESARROLLO DEL ACTA</div>
            <ol class="lista lista-numerada">
                <li>Se da inicio a la reunión con el fin de formalizar la apertura del proceso de contratación.</li>
                <li>Se verifica la existencia del Certificado de Disponibilidad Presupuestal CDP No. {proceso.get('cdp_numero', '')} 
                que respalda el proceso por valor de {formato_moneda(proceso.get('valor_presupuestado', 0))}.</li>
                <li>Se revisan los estudios previos y se aprueban para dar inicio al proceso.</li>
                <li>Se aprueba el cronograma del proceso de contratación.</li>
                <li>Se establece como fecha límite para recepción de propuestas el {formato_fecha(proceso.get('fecha_cierre', ''))}.</li>
                <li>Se ordena la publicación de la invitación pública en lugar visible de la institución.</li>
            </ol>
        </div>
        
        <p style="margin-top:15px;">No siendo otro el objeto de la presente acta, se da por terminada y se firma por quienes en ella intervinieron.</p>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 5: ACTA DESIGNACIÓN EVALUADOR ====================
def plantilla_acta_evaluador(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    evaluador_nombre = proceso.get('evaluador_nombre', entidad.get('rector_nombre', ''))
    evaluador_cedula = proceso.get('evaluador_cedula', entidad.get('rector_cedula', ''))
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta Designación Evaluador - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE DESIGNACIÓN DEL EVALUADOR', entidad.get('logo_entidad'))}
        
        <p class="centrado"><strong>CONTRATO DE {proceso.get('tipo_contrato', 'SUMINISTRO').upper()}</strong></p>
        
        <p style="margin-top:15px;">El Consejo Directivo de la <strong>{entidad.get('nombre', '')}</strong>, en uso de sus facultades legales y,</p>
        
        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO:</div>
            <div class="considerando">
                <p>Que se requiere designar un evaluador para el proceso de contratación No. {proceso.get('numero_proceso', '')}.</p>
                <p>Que el evaluador debe ser una persona idónea con conocimiento del objeto a contratar.</p>
                <p>Que se debe garantizar la transparencia y objetividad en la evaluación de las propuestas.</p>
                <p>Que en mérito de lo anterior,</p>
            </div>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">RESUELVE:</div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">PRIMERO:</span> Designar como evaluador del proceso de contratación 
                No. {proceso.get('numero_proceso', '')} a <strong>{evaluador_nombre}</strong>, identificado(a) con 
                cédula de ciudadanía No. <strong>{evaluador_cedula}</strong>.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">SEGUNDO:</span> El evaluador designado tendrá las siguientes funciones:</p>
                <ul class="lista lista-viñetas">
                    <li>Verificar el cumplimiento de los requisitos habilitantes de los proponentes</li>
                    <li>Evaluar las propuestas técnicas y económicas presentadas</li>
                    <li>Elaborar el informe de evaluación y recomendación</li>
                    <li>Recomendar la adjudicación o declaratoria de desierto del proceso</li>
                </ul>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">TERCERO:</span> Notificar al evaluador designado para su aceptación.</p>
            </div>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        <div class="firma-unica">
            <div class="linea" style="margin: 0 auto;"></div>
            <div class="nombre">CONSEJO DIRECTIVO</div>
            <div class="entidad">{entidad.get('nombre', '')}</div>
        </div>
    </body>
    </html>
    '''

# ==================== PLANTILLA 6: PRESUPUESTO OFICIAL ====================
def plantilla_presupuesto_oficial(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    total = sum(item.get('valor_total', 0) for item in items) if items else proceso.get('valor_presupuestado', 0)
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Presupuesto Oficial - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'PRESUPUESTO OFICIAL', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <table class="tabla">
                <tr><td style="width:30%;"><strong>PROCESO No.:</strong></td><td>{proceso.get('numero_proceso', '')}</td></tr>
                <tr><td><strong>OBJETO:</strong></td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td><strong>MODALIDAD:</strong></td><td>Proceso de Selección régimen especial de contratación</td></tr>
                <tr><td><strong>VIGENCIA:</strong></td><td>{proceso.get('vigencia', '')}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">DETALLE DEL PRESUPUESTO</div>
            {generar_tabla_items(items)}
        </div>
        
        <div class="seccion">
            <table class="tabla">
                <tr><th colspan="2">RESUMEN PRESUPUESTAL</th></tr>
                <tr><td style="width:50%;">Subtotal</td><td style="text-align:right;">{formato_moneda(total)}</td></tr>
                <tr><td>IVA</td><td style="text-align:right;">{formato_moneda(0)}</td></tr>
                <tr class="total-fila"><td>TOTAL PRESUPUESTO OFICIAL</td><td style="text-align:right;">{formato_moneda(total)}</td></tr>
            </table>
            <p style="margin-top:10px;"><strong>SON:</strong> {numero_a_letras(total)}</p>
        </div>
        
        <div class="seccion">
            <table class="tabla">
                <tr><th colspan="2">DISPONIBILIDAD PRESUPUESTAL</th></tr>
                <tr><td style="width:50%;">CDP No.</td><td>{proceso.get('cdp_numero', '')}</td></tr>
                <tr><td>Rubro Presupuestal</td><td>{proceso.get('rubro_presupuestal', '')}</td></tr>
                <tr><td>Fuente de Recursos</td><td>{proceso.get('fuente_recursos', '')}</td></tr>
                <tr><td>Valor Disponible</td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
            </table>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 7: ACTA INICIO RECEPCIÓN PROPUESTAS ====================
def plantilla_acta_recepcion_propuestas(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta Inicio Recepción Propuestas - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE INICIO PARA RECEPCIÓN DE PROPUESTAS', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <table class="tabla">
                <tr><td style="width:25%;"><strong>PROCESO No.:</strong></td><td>{proceso.get('numero_proceso', '')}</td></tr>
                <tr><td><strong>OBJETO:</strong></td><td>{proceso.get('objeto_contrato', '')}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <p>En las instalaciones de la <strong>{entidad.get('nombre', '')}</strong>, ubicada en {entidad.get('direccion', '')}, 
            municipio de {entidad.get('municipio', '')}, siendo las 8:00 a.m. del día {formato_fecha(proceso.get('fecha_apertura', ''))}, 
            se da inicio formal a la recepción de propuestas para el proceso de contratación de la referencia.</p>
        </div>
        
        <div class="seccion">
            <p>Se informa a los interesados que las propuestas serán recibidas en la Secretaría de la institución hasta el día 
            <strong>{formato_fecha(proceso.get('fecha_cierre', ''))}</strong>, en horario de 8:00 a.m. a 5:00 p.m.</p>
        </div>
        
        <div class="seccion">
            <p>Las propuestas deben ser entregadas en sobre cerrado, debidamente identificado con el nombre del proponente y 
            el número del proceso de contratación.</p>
        </div>
        
        <p style="margin-top:15px;">No siendo otro el objeto de la presente acta, se firma para constancia.</p>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 8: ACTA CIERRE Y APERTURA DE SOBRES ====================
def plantilla_acta_cierre_sobres(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta Cierre y Apertura de Sobres - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE CIERRE Y APERTURA DE SOBRES', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <table class="tabla">
                <tr><td style="width:25%;"><strong>PROCESO No.:</strong></td><td>{proceso.get('numero_proceso', '')}</td></tr>
                <tr><td><strong>OBJETO:</strong></td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td><strong>FECHA DE CIERRE:</strong></td><td>{formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td><strong>HORA DE CIERRE:</strong></td><td>5:00 p.m.</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <p>En las instalaciones de la <strong>{entidad.get('nombre', '')}</strong>, ubicada en {entidad.get('direccion', '')}, 
            municipio de {entidad.get('municipio', '')}, siendo las 5:00 p.m. del día {formato_fecha(proceso.get('fecha_cierre', ''))}, 
            se procede a realizar el cierre del proceso y la apertura de los sobres con las propuestas presentadas.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">ASISTENTES</div>
            <table class="tabla">
                <tr><th>Nombre</th><th>Cargo</th><th>Identificación</th></tr>
                <tr>
                    <td>{entidad.get('rector_nombre', '')}</td>
                    <td>Rector - Ordenador del Gasto</td>
                    <td>C.C. {entidad.get('rector_cedula', '')}</td>
                </tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">PROPUESTAS RECIBIDAS</div>
            <p>Se procede a la apertura de los sobres y se registran las siguientes propuestas:</p>
            <table class="tabla">
                <tr><th>No.</th><th>Proponente</th><th>Identificación</th><th>Valor Propuesta</th></tr>
                <tr>
                    <td>1</td>
                    <td>{proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[PENDIENTE ADJUDICACIÓN]'}</td>
                    <td>{proveedor.get('identificacion', proveedor.get('cedula', '')) if proveedor else '-'}</td>
                    <td>{formato_moneda(proceso.get('valor_presupuestado', 0))}</td>
                </tr>
            </table>
        </div>
        
        <p style="margin-top:15px;">Se da por terminada la diligencia de cierre y apertura de sobres, firmando para constancia quienes en ella intervinieron.</p>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_cierre', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 9: INFORME RECEPCIÓN DE OFERTAS ====================
def plantilla_informe_ofertas(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Informe Recepción de Ofertas - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'INFORME DE RECEPCIÓN DE OFERTAS', entidad.get('logo_entidad'))}
        
        <p><strong>PROCESO No.:</strong> {proceso.get('numero_proceso', '')}</p>
        <p><strong>OBJETO:</strong> {proceso.get('objeto_contrato', '')}</p>
        
        <div class="seccion">
            <p>El suscrito ordenador del gasto de la <strong>{entidad.get('nombre', '')}</strong>, presenta el informe de 
            las ofertas recibidas en el proceso de contratación de la referencia:</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">OFERTAS RECIBIDAS</div>
            <table class="tabla">
                <tr><th>No.</th><th>Proponente</th><th>Identificación</th><th>Valor Propuesta</th></tr>
                <tr>
                    <td>1</td>
                    <td>{proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[PENDIENTE]'}</td>
                    <td>{proveedor.get('identificacion', proveedor.get('cedula', '')) if proveedor else '-'}</td>
                    <td>{formato_moneda(proceso.get('valor_presupuestado', 0))}</td>
                </tr>
            </table>
        </div>
        
        <div class="seccion">
            <p>Las propuestas serán sometidas al proceso de evaluación conforme a los criterios establecidos en la invitación pública.</p>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_cierre', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 10: EVALUACIÓN Y PUBLICACIÓN DE RESULTADOS ====================
def plantilla_evaluacion_resultados(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    nombre_proveedor = proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[PENDIENTE]'
    
    # Obtener ofertas del proceso
    ofertas = proceso.get('ofertas', [])
    
    # Generar filas de la tabla de ofertas
    ofertas_html = ""
    if ofertas:
        # Ordenar por calificación descendente
        ofertas_ordenadas = sorted(ofertas, key=lambda x: x.get('calificacion', 0), reverse=True)
        
        for idx, oferta in enumerate(ofertas_ordenadas):
            doc = oferta.get('proveedor_documento', '')
            tipo = oferta.get('proveedor_tipo', 'natural')
            doc_formateado = formato_cedula(doc) if tipo == 'natural' else formato_nit(doc)
            cumple = "SÍ" if oferta.get('cumple_requisitos', True) else "NO"
            clase_fila = 'total-fila' if idx == 0 else ''
            
            ofertas_html += f'''
                <tr class="{clase_fila}">
                    <td>{oferta.get('proveedor_nombre', '')}</td>
                    <td style="text-align:center;">{doc_formateado}</td>
                    <td style="text-align:right;">{formato_moneda(oferta.get('valor_ofertado', 0))}</td>
                    <td style="text-align:center;">{oferta.get('calificacion', 0)}%</td>
                    <td style="text-align:center;">{cumple}</td>
                </tr>
            '''
        
        # Recomendación basada en el ganador
        ganador = ofertas_ordenadas[0] if ofertas_ordenadas else None
        recomendacion = ""
        if ganador:
            recomendacion = f'''<p>Con base en la evaluación realizada, se recomienda adjudicar el contrato al proponente 
            <strong>{ganador.get('proveedor_nombre', '')}</strong>, identificado con documento <strong>{ganador.get('proveedor_documento', '')}</strong>, 
            por cumplir con todos los requisitos habilitantes y obtener el mayor puntaje 
            en la evaluación ({ganador.get('calificacion', 0)}%), con una propuesta por valor de <strong>{formato_moneda(ganador.get('valor_ofertado', 0))}</strong>.</p>'''
    else:
        ofertas_html = f'''
            <tr>
                <td>{nombre_proveedor}</td>
                <td style="text-align:center;">-</td>
                <td style="text-align:right;">{formato_moneda(proceso.get('valor_presupuestado', 0))}</td>
                <td style="text-align:center;">100%</td>
                <td style="text-align:center;">SÍ</td>
            </tr>
        '''
        recomendacion = f'''<p>Con base en la evaluación realizada, se recomienda adjudicar el contrato al proponente 
            <strong>{nombre_proveedor}</strong>, por cumplir con todos los requisitos habilitantes y obtener el mayor puntaje 
            en la evaluación técnica y económica, con una propuesta por valor de <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong>.</p>'''
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Evaluación y Publicación de Resultados - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'EVALUACIÓN Y PUBLICACIÓN DEL INFORME DE RESULTADOS', entidad.get('logo_entidad'))}
        
        <p><strong>PROCESO No.:</strong> {proceso.get('numero_proceso', '')}</p>
        <p><strong>OBJETO:</strong> {proceso.get('objeto_contrato', '')}</p>
        
        <div class="seccion">
            <p>El evaluador designado para el proceso de contratación presenta el informe de evaluación de las propuestas recibidas:</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">1. CRITERIOS DE EVALUACIÓN</div>
            <table class="tabla">
                <tr><th>Criterio</th><th>Peso</th></tr>
                <tr><td>Cumplimiento requisitos habilitantes</td><td style="text-align:center;">Habilitante</td></tr>
                <tr><td>Precio más favorable</td><td style="text-align:center;">70%</td></tr>
                <tr><td>Garantía ofrecida</td><td style="text-align:center;">20%</td></tr>
                <tr><td>Plazo de entrega</td><td style="text-align:center;">10%</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">2. CUADRO DE EVALUACIÓN DE OFERTAS</div>
            <table class="tabla">
                <tr>
                    <th>Proponente</th>
                    <th>Documento</th>
                    <th>Valor Ofertado</th>
                    <th>Calificación</th>
                    <th>Cumple</th>
                </tr>
                {ofertas_html}
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">3. RECOMENDACIÓN</div>
            {recomendacion}
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_cierre', ''))}
        </div>
        
        {generar_firma_unica({'nombre': proceso.get('evaluador_nombre', entidad.get('rector_nombre', '')), 'cedula': proceso.get('evaluador_cedula', entidad.get('rector_cedula', ''))}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 11: ACTA RECEPCIÓN OBSERVACIONES ====================
def plantilla_acta_observaciones(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta Recepción Observaciones - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE INICIO A RECEPCIÓN DE OBSERVACIONES', entidad.get('logo_entidad'))}
        
        <p><strong>PROCESO No.:</strong> {proceso.get('numero_proceso', '')}</p>
        
        <div class="seccion">
            <p>El suscrito ordenador del gasto de la <strong>{entidad.get('nombre', '')}</strong>, identificada con NIT 
            <strong>{entidad.get('nit', '')}</strong>, certifica que a partir de la fecha se abre el período para la 
            recepción de observaciones al informe de evaluación del proceso de contratación de la referencia.</p>
        </div>
        
        <div class="seccion">
            <p>Las observaciones podrán ser presentadas por escrito en la Secretaría de la institución dentro de los 
            <strong>tres (3) días hábiles</strong> siguientes a la publicación del informe de evaluación.</p>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_cierre', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 12: RESPUESTA A OBSERVACIONES ====================
def plantilla_respuesta_observaciones(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Respuesta a Observaciones - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'RESPUESTA A LAS OBSERVACIONES DEL INFORME DE EVALUACIÓN', entidad.get('logo_entidad'))}
        
        <p><strong>PROCESO No.:</strong> {proceso.get('numero_proceso', '')}</p>
        
        <div class="seccion">
            <p>El suscrito ordenador del gasto de la <strong>{entidad.get('nombre', '')}</strong>, identificada con NIT 
            <strong>{entidad.get('nit', '')}</strong>, certifica que vencido el término para la presentación de observaciones 
            al informe de evaluación del proceso de contratación de la referencia, <strong>NO SE RECIBIERON OBSERVACIONES</strong>.</p>
        </div>
        
        <div class="seccion">
            <p>En consecuencia, se procede a la adjudicación del proceso conforme a la recomendación del evaluador.</p>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_adjudicacion', proceso.get('fecha_cierre', '')))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 13: RESOLUCIÓN DE ADJUDICACIÓN ====================
def plantilla_resolucion_adjudicacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    nombre_proveedor = proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[CONTRATISTA]'
    id_proveedor = proveedor.get('identificacion', proveedor.get('cedula', '')) if proveedor else '[ID]'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Resolución de Adjudicación - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'RESOLUCIÓN RECTORAL DE ADJUDICACIÓN', entidad.get('logo_entidad'))}
        
        <p class="centrado" style="margin-bottom:20px;">
            <strong>"Por medio de la cual se adjudica el proceso de contratación No. {proceso.get('numero_proceso', '')}"</strong>
        </p>
        
        <p>El Rector de la <strong>{entidad.get('nombre', '')}</strong>, en uso de sus facultades legales y,</p>
        
        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO:</div>
            <div class="considerando">
                <p>Que mediante Resolución de Apertura se ordenó la apertura del proceso de contratación No. {proceso.get('numero_proceso', '')} 
                cuyo objeto es: {proceso.get('objeto_contrato', '')}.</p>
                <p>Que se publicó la invitación pública y se recibieron propuestas de los interesados.</p>
                <p>Que el evaluador designado presentó el informe de evaluación recomendando la adjudicación del contrato.</p>
                <p>Que vencido el término para presentar observaciones, no se recibieron observaciones al informe de evaluación.</p>
                <p>Que en mérito de lo expuesto,</p>
            </div>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">RESUELVE:</div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO PRIMERO:</span> Adjudicar el proceso de contratación No. {proceso.get('numero_proceso', '')} 
                a <strong>{nombre_proveedor}</strong>, identificado(a) con {id_proveedor}, por valor de 
                <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong> ({numero_a_letras(proceso.get('valor_presupuestado', 0))}).</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO SEGUNDO:</span> Comunicar al contratista adjudicado la aceptación de su oferta.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO TERCERO:</span> La presente resolución rige a partir de la fecha de su expedición.</p>
            </div>
        </div>
        
        <p style="margin-top:20px;">COMUNÍQUESE Y CÚMPLASE</p>
        
        <div class="lugar-fecha">
            Dado en {entidad.get('municipio', '')}, a los {formato_fecha(proceso.get('fecha_adjudicacion', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 14: COMUNICACIÓN ACEPTACIÓN OFERTA ====================
def plantilla_comunicacion_aceptacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    nombre_proveedor = proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[CONTRATISTA]'
    id_proveedor = proveedor.get('identificacion', proveedor.get('cedula', '')) if proveedor else '[ID]'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Comunicación Aceptación Oferta - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'COMUNICACIÓN DE ACEPTACIÓN DE LA OFERTA', entidad.get('logo_entidad'))}
        
        <div class="lugar-fecha" style="text-align:left;">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_adjudicacion', ''))}
        </div>
        
        <div class="seccion">
            <p><strong>Señor(a)</strong></p>
            <p><strong>{nombre_proveedor}</strong></p>
            <p>{id_proveedor}</p>
            <p>La ciudad</p>
        </div>
        
        <div class="seccion">
            <p><strong>Asunto:</strong> Comunicación de Aceptación de Oferta - Proceso No. {proceso.get('numero_proceso', '')}</p>
        </div>
        
        <div class="seccion">
            <p>Cordial saludo,</p>
            <p>Me permito comunicarle que su propuesta presentada en el marco del proceso de contratación de la referencia, 
            cuyo objeto es <strong>{proceso.get('objeto_contrato', '')}</strong>, ha sido aceptada por la 
            <strong>{entidad.get('nombre', '')}</strong>.</p>
        </div>
        
        <div class="seccion">
            <p>Por lo anterior, lo invito a suscribir el respectivo contrato dentro de los términos establecidos, 
            cumpliendo con los siguientes requisitos:</p>
            <ul class="lista lista-numerada">
                <li>Presentarse en la Secretaría de la institución para la firma del contrato</li>
                <li>Aportar certificación bancaria actualizada para efectos del pago</li>
                <li>Presentar los documentos actualizados requeridos para la contratación</li>
            </ul>
        </div>
        
        <p style="margin-top:15px;">Atentamente,</p>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 15: CONTRATO ====================
def plantilla_contrato(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    nombre_proveedor = proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[CONTRATISTA]'
    id_proveedor = proveedor.get('identificacion', proveedor.get('cedula', '')) if proveedor else '[ID]'
    rep_legal = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[REP. LEGAL]'
    rep_legal_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', '')) if proveedor else '[CÉDULA]'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Contrato - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), f'CONTRATO DE {proceso.get("tipo_contrato", "SUMINISTRO").upper()}', entidad.get('logo_entidad'))}
        
        {generar_info_proceso(proceso, entidad)}
        
        <div class="seccion">
            <p>Entre los suscritos, por una parte <strong>{entidad.get('rector_nombre', '')}</strong>, mayor de edad, 
            identificado(a) con cédula de ciudadanía No. <strong>{entidad.get('rector_cedula', '')}</strong>, 
            quien actúa en calidad de Rector(a) y Ordenador del Gasto de la <strong>{entidad.get('nombre', '')}</strong>, 
            identificada con NIT <strong>{entidad.get('nit', '')}</strong>, quien en adelante se denominará <strong>LA INSTITUCIÓN EDUCATIVA</strong>; 
            y por otra parte <strong>{rep_legal}</strong>, mayor de edad, identificado(a) con cédula de ciudadanía No. 
            <strong>{rep_legal_cedula}</strong>, quien actúa en nombre y representación de <strong>{nombre_proveedor}</strong>, 
            identificado(a) con {id_proveedor}, quien en adelante se denominará <strong>EL CONTRATISTA</strong>, 
            hemos convenido celebrar el presente contrato, el cual se regirá por las siguientes cláusulas:</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA PRIMERA. OBJETO:</div>
            <p>EL CONTRATISTA se obliga para con LA INSTITUCIÓN EDUCATIVA a <strong>{proceso.get('objeto_contrato', '')}</strong>, 
            de conformidad con las especificaciones técnicas establecidas en los estudios previos y la propuesta presentada.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA SEGUNDA. OBLIGACIONES DEL CONTRATISTA:</div>
            <ul class="lista lista-numerada">
                <li>Entregar los bienes/servicios contratados en las condiciones de calidad, cantidad y oportunidad pactadas.</li>
                <li>Cumplir con las especificaciones técnicas establecidas en los estudios previos.</li>
                <li>Mantener los precios ofertados durante la vigencia del contrato.</li>
                <li>Responder por la calidad de los bienes/servicios entregados.</li>
                <li>Cumplir con las obligaciones tributarias y de seguridad social.</li>
            </ul>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA TERCERA. OBLIGACIONES DE LA INSTITUCIÓN EDUCATIVA:</div>
            <ul class="lista lista-numerada">
                <li>Pagar al CONTRATISTA el valor del contrato en los términos pactados.</li>
                <li>Suministrar la información necesaria para la ejecución del contrato.</li>
                <li>Ejercer la supervisión del contrato.</li>
                <li>Recibir a satisfacción los bienes/servicios contratados.</li>
            </ul>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA CUARTA. VALOR Y FORMA DE PAGO:</div>
            <p>El valor del presente contrato es de <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong> 
            ({numero_a_letras(proceso.get('valor_presupuestado', 0))}), que será pagado un solo pago contra entrega 
            a satisfacción de los bienes/servicios, previo recibo a satisfacción por parte del supervisor del contrato.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA QUINTA. PLAZO DE EJECUCIÓN:</div>
            <p>El plazo de ejecución del contrato será de <strong>{proceso.get('plazo_dias', 0)} días calendario</strong>, 
            contados a partir de la suscripción del acta de inicio.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA SEXTA. CDP Y RCP:</div>
            <p>El presente contrato cuenta con respaldo presupuestal mediante Certificado de Disponibilidad Presupuestal 
            CDP No. <strong>{proceso.get('cdp_numero', '')}</strong> y Registro Presupuestal del Compromiso RCP.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA SÉPTIMA. SUPERVISIÓN:</div>
            <p>La supervisión del presente contrato estará a cargo del Rector(a) de LA INSTITUCIÓN EDUCATIVA o quien este designe.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA OCTAVA. DOMICILIO:</div>
            <p>Para todos los efectos legales, las partes fijan como domicilio contractual el municipio de 
            <strong>{entidad.get('municipio', '')}</strong>.</p>
        </div>
        
        <p style="margin-top:20px;">Para constancia se firma en {entidad.get('municipio', '')}, a los {formato_fecha(proceso.get('fecha_inicio_contrato', proceso.get('fecha_adjudicacion', '')))}.</p>
        
        {generar_firmas_dobles(
            {'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')},
            proveedor,
            entidad,
            entidad.get('logo_firma_rector')
        )}
    </body>
    </html>
    '''

# ==================== PLANTILLA 16: ANEXO 1 - ESPECIFICACIONES TÉCNICAS ====================
def plantilla_anexo_especificaciones(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Anexo 1 Especificaciones - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ANEXO 1 - ESPECIFICACIONES TÉCNICAS', entidad.get('logo_entidad'))}
        
        {generar_info_proceso(proceso, entidad)}
        
        <div class="seccion">
            <p>El presente anexo hace parte integral del contrato No. {proceso.get('numero_proceso', '')} y contiene 
            las especificaciones técnicas de los bienes/servicios a suministrar:</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">CLÁUSULA PRIMERA. OBJETO</div>
            <p>EL CONTRATISTA se obliga a entregar a LA INSTITUCIÓN EDUCATIVA los siguientes bienes/servicios:</p>
            {generar_tabla_items(items)}
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">ESPECIFICACIONES DE ENTREGA</div>
            <ul class="lista lista-viñetas">
                <li><strong>Lugar de entrega:</strong> Instalaciones de la {entidad.get('nombre', '')}</li>
                <li><strong>Dirección:</strong> {entidad.get('direccion', '')}, {entidad.get('municipio', '')}</li>
                <li><strong>Plazo:</strong> {proceso.get('plazo_dias', 0)} días calendario</li>
                <li><strong>Horario:</strong> Lunes a Viernes de 8:00 a.m. a 5:00 p.m.</li>
            </ul>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_inicio_contrato', proceso.get('fecha_adjudicacion', '')))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 17: ANEXO 2 - INTERVENTORÍA ====================
def plantilla_anexo_interventoria(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    interventor_nombre = proceso.get('interventor_nombre', entidad.get('rector_nombre', ''))
    interventor_cedula = proceso.get('interventor_cedula', entidad.get('rector_cedula', ''))
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Anexo 2 Interventoría - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ANEXO 2 - DESIGNACIÓN DE INTERVENTOR', entidad.get('logo_entidad'))}
        
        {generar_info_proceso(proceso, entidad)}
        
        <div class="seccion">
            <p>En desarrollo de la CLÁUSULA SÉPTIMA del contrato No. {proceso.get('numero_proceso', '')}, 
            se designa como interventor del contrato a:</p>
        </div>
        
        <div class="seccion">
            <table class="tabla">
                <tr><td style="width:30%;"><strong>Nombre:</strong></td><td>{interventor_nombre}</td></tr>
                <tr><td><strong>Identificación:</strong></td><td>C.C. {interventor_cedula}</td></tr>
                <tr><td><strong>Cargo:</strong></td><td>Interventor del Contrato</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">FUNCIONES DEL INTERVENTOR</div>
            <ul class="lista lista-numerada">
                <li>Verificar el cumplimiento del objeto del contrato</li>
                <li>Realizar seguimiento a la ejecución del contrato</li>
                <li>Certificar el recibido a satisfacción de los bienes/servicios</li>
                <li>Autorizar los pagos previa verificación del cumplimiento</li>
                <li>Informar cualquier novedad al ordenador del gasto</li>
                <li>Suscribir el acta de liquidación del contrato</li>
            </ul>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_inicio_contrato', proceso.get('fecha_adjudicacion', '')))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 18: ACTA DE INICIO ====================
def plantilla_acta_inicio(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta de Inicio - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE INICIO DEL CONTRATO', entidad.get('logo_entidad'))}
        
        {generar_info_proceso(proceso, entidad)}
        
        <div class="seccion">
            <p>En {entidad.get('municipio', '')}, a los {formato_fecha(proceso.get('fecha_inicio_contrato', ''))}, 
            se reunieron el ordenador del gasto de la <strong>{entidad.get('nombre', '')}</strong> y el contratista, 
            con el fin de suscribir el acta de inicio del contrato No. {proceso.get('numero_proceso', '')}.</p>
        </div>
        
        <div class="seccion">
            <table class="tabla">
                <tr><th colspan="2">DATOS DEL CONTRATO</th></tr>
                <tr><td style="width:30%;"><strong>Contrato No.:</strong></td><td>{proceso.get('numero_proceso', '')}</td></tr>
                <tr><td><strong>Objeto:</strong></td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td><strong>Valor:</strong></td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
                <tr><td><strong>Plazo:</strong></td><td>{proceso.get('plazo_dias', 0)} días calendario</td></tr>
                <tr><td><strong>Fecha de inicio:</strong></td><td>{formato_fecha(proceso.get('fecha_inicio_contrato', ''))}</td></tr>
                <tr><td><strong>Fecha de terminación:</strong></td><td>{formato_fecha(proceso.get('fecha_fin_contrato', ''))}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <p>A partir de la fecha de suscripción de la presente acta, el contratista cuenta con 
            <strong>{proceso.get('plazo_dias', 0)} días calendario</strong> para ejecutar el objeto del contrato.</p>
        </div>
        
        <p style="margin-top:20px;">Para constancia se firma por las partes intervinientes.</p>
        
        {generar_firmas_dobles(
            {'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')},
            proveedor,
            entidad,
            entidad.get('logo_firma_rector')
        )}
    </body>
    </html>
    '''

# ==================== PLANTILLA 19: ACTA DE FINALIZACIÓN ====================
def plantilla_acta_finalizacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta de Finalización - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE FINALIZACIÓN DEL CONTRATO', entidad.get('logo_entidad'))}
        
        {generar_info_proceso(proceso, entidad)}
        
        <div class="seccion">
            <p>En {entidad.get('municipio', '')}, a los {formato_fecha(proceso.get('fecha_fin_contrato', ''))}, 
            se reunieron el ordenador del gasto de la <strong>{entidad.get('nombre', '')}</strong> y el contratista, 
            con el fin de suscribir el acta de finalización del contrato No. {proceso.get('numero_proceso', '')}.</p>
        </div>
        
        <div class="seccion">
            <table class="tabla">
                <tr><th colspan="2">RESUMEN DE EJECUCIÓN</th></tr>
                <tr><td style="width:30%;"><strong>Fecha de inicio:</strong></td><td>{formato_fecha(proceso.get('fecha_inicio_contrato', ''))}</td></tr>
                <tr><td><strong>Fecha de terminación:</strong></td><td>{formato_fecha(proceso.get('fecha_fin_contrato', ''))}</td></tr>
                <tr><td><strong>Plazo ejecutado:</strong></td><td>{proceso.get('plazo_dias', 0)} días calendario</td></tr>
                <tr><td><strong>Valor ejecutado:</strong></td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <p>Se deja constancia que el contratista cumplió con el objeto del contrato, entregando los bienes/servicios 
            contratados de conformidad con las especificaciones técnicas establecidas.</p>
        </div>
        
        <p style="margin-top:20px;">Para constancia se firma por las partes intervinientes.</p>
        
        {generar_firmas_dobles(
            {'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')},
            proveedor,
            entidad,
            entidad.get('logo_firma_rector')
        )}
    </body>
    </html>
    '''

# ==================== PLANTILLA 20: RECIBIDO A SATISFACCIÓN ====================
def plantilla_recibido_satisfaccion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Recibido a Satisfacción - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'CERTIFICADO DE RECIBIDO A SATISFACCIÓN', entidad.get('logo_entidad'))}
        
        {generar_info_proceso(proceso, entidad)}
        
        <div class="seccion">
            <p>El suscrito ordenador del gasto e interventor del contrato No. {proceso.get('numero_proceso', '')}, 
            certifica que el contratista ha cumplido satisfactoriamente con el objeto del contrato, 
            entregando los siguientes bienes/servicios:</p>
        </div>
        
        <div class="seccion">
            {generar_tabla_items(items)}
        </div>
        
        <div class="seccion">
            <p>Por lo anterior, se expide el presente certificado de recibido a satisfacción, requisito previo 
            para el trámite del pago correspondiente.</p>
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_fin_contrato', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# ==================== PLANTILLA 21: ACTA DE LIQUIDACIÓN ====================
def plantilla_acta_liquidacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta de Liquidación - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE LIQUIDACIÓN DEL CONTRATO', entidad.get('logo_entidad'))}
        
        {generar_info_proceso(proceso, entidad)}
        
        <div class="seccion">
            <p>En {entidad.get('municipio', '')}, a los {formato_fecha(proceso.get('fecha_fin_contrato', ''))}, 
            se reunieron el ordenador del gasto de la <strong>{entidad.get('nombre', '')}</strong> y el contratista, 
            con el fin de liquidar de común acuerdo el contrato No. {proceso.get('numero_proceso', '')}.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">BALANCE FINANCIERO</div>
            <table class="tabla">
                <tr><th>Concepto</th><th>Valor</th></tr>
                <tr><td>Valor del contrato</td><td style="text-align:right;">{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
                <tr><td>Valor ejecutado</td><td style="text-align:right;">{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
                <tr><td>Valor pagado</td><td style="text-align:right;">{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
                <tr class="total-fila"><td>Saldo a favor/cargo</td><td style="text-align:right;">{formato_moneda(0)}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">DECLARACIONES</div>
            <p>Las partes declaran:</p>
            <ul class="lista lista-numerada">
                <li>Que el contrato se ejecutó en su totalidad conforme a las especificaciones pactadas.</li>
                <li>Que el contratista recibió el pago total del valor del contrato.</li>
                <li>Que no existen reclamaciones pendientes entre las partes.</li>
                <li>Que se dan paz y salvo mutuamente por todo concepto derivado del contrato.</li>
            </ul>
        </div>
        
        <p style="margin-top:20px;">Para constancia se firma por las partes intervinientes, a los {formato_fecha(proceso.get('fecha_fin_contrato', ''))}.</p>
        
        {generar_firmas_dobles(
            {'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')},
            proveedor,
            entidad,
            entidad.get('logo_firma_rector')
        )}
    </body>
    </html>
    '''

# ==================== PLANTILLA 22: CERTIFICACIÓN DE EXPERIENCIA ====================
def plantilla_certificacion_experiencia(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    nombre_proveedor = proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[CONTRATISTA]'
    rep_legal = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[REP. LEGAL]'
    rep_legal_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', '')) if proveedor else '[CÉDULA]'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Certificación de Experiencia - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'CERTIFICACIÓN DE EXPERIENCIA', entidad.get('logo_entidad'))}
        
        <div class="lugar-fecha" style="text-align:left;">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_cierre', ''))}
        </div>
        
        <div class="seccion">
            <p><strong>Señor(a)</strong></p>
            <p><strong>{entidad.get('rector_nombre', '')}</strong></p>
            <p>Rector(a)</p>
            <p>{entidad.get('nombre', '')}</p>
            <p>La ciudad</p>
        </div>
        
        <div class="seccion">
            <p><strong>Asunto:</strong> Certificación de Experiencia - Proceso No. {proceso.get('numero_proceso', '')}</p>
        </div>
        
        <div class="seccion">
            <p>Yo, <strong>{rep_legal}</strong>, identificado(a) con cédula de ciudadanía No. <strong>{rep_legal_cedula}</strong>, 
            actuando en nombre y representación de <strong>{nombre_proveedor}</strong>, certifico que cuento con la experiencia 
            necesaria para ejecutar el objeto del proceso de contratación de la referencia.</p>
        </div>
        
        <div class="seccion">
            <p>Declaro que la información aquí suministrada es veraz y puede ser verificada por la entidad contratante.</p>
        </div>
        
        <p style="margin-top:15px;">Atentamente,</p>
        
        {generar_firma_contratista(proveedor)}
    </body>
    </html>
    '''

# ==================== PLANTILLA 23: DECLARACIÓN NO INHABILIDADES ====================
def plantilla_declaracion_inhabilidades(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    nombre_proveedor = proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[CONTRATISTA]'
    rep_legal = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[REP. LEGAL]'
    rep_legal_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', '')) if proveedor else '[CÉDULA]'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Declaración No Inhabilidades - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'DECLARACIÓN DE NO ESTAR INCURSO EN INHABILIDADES NI INCOMPATIBILIDADES', entidad.get('logo_entidad'))}
        
        <div class="lugar-fecha" style="text-align:left;">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_cierre', ''))}
        </div>
        
        <div class="seccion">
            <p><strong>Señor(a)</strong></p>
            <p><strong>{entidad.get('rector_nombre', '')}</strong></p>
            <p>Rector(a)</p>
            <p>{entidad.get('nombre', '')}</p>
            <p>La ciudad</p>
        </div>
        
        <div class="seccion">
            <p><strong>Referencia:</strong> Proceso No. {proceso.get('numero_proceso', '')}</p>
            <p><strong>Asunto:</strong> Declaración de No Estar Incurso en Inhabilidades ni Incompatibilidades</p>
        </div>
        
        <div class="seccion">
            <p>Cordial saludo,</p>
            <p>Yo, <strong>{rep_legal}</strong>, identificado(a) con cédula de ciudadanía No. <strong>{rep_legal_cedula}</strong>, 
            actuando en nombre propio y/o en representación de <strong>{nombre_proveedor}</strong>,</p>
        </div>
        
        <div class="seccion">
            <p><strong>DECLARO BAJO LA GRAVEDAD DE JURAMENTO QUE:</strong></p>
            <ul class="lista lista-numerada">
                <li>No me encuentro incurso en ninguna de las causales de inhabilidad e incompatibilidad señaladas en 
                la Constitución Política y la Ley para contratar con entidades estatales.</li>
                <li>No me encuentro reportado en el Boletín de Responsables Fiscales de la Contraloría General de la República.</li>
                <li>No tengo antecedentes disciplinarios vigentes ante la Procuraduría General de la Nación.</li>
                <li>No tengo antecedentes judiciales vigentes.</li>
                <li>No tengo conflicto de intereses para participar en el presente proceso de contratación.</li>
            </ul>
        </div>
        
        <p style="margin-top:15px;">Atentamente,</p>
        
        {generar_firma_contratista(proveedor)}
    </body>
    </html>
    '''

# ==================== PLANTILLA 24: ACEPTACIÓN DEL CONTRATO ====================
def plantilla_aceptacion_contrato(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    nombre_proveedor = proveedor.get('razon_social', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[CONTRATISTA]'
    rep_legal = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')) if proveedor else '[REP. LEGAL]'
    rep_legal_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', '')) if proveedor else '[CÉDULA]'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Aceptación del Contrato - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACEPTACIÓN DEL CONTRATO', entidad.get('logo_entidad'))}
        
        <div class="lugar-fecha" style="text-align:left;">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_cierre', ''))}
        </div>
        
        <div class="seccion">
            <p><strong>Señor(a)</strong></p>
            <p><strong>{entidad.get('rector_nombre', '')}</strong></p>
            <p>Rector(a)</p>
            <p>{entidad.get('nombre', '')}</p>
            <p>La ciudad</p>
        </div>
        
        <div class="seccion">
            <p><strong>Asunto:</strong> Aceptación del Contrato No. {proceso.get('numero_proceso', '')}</p>
        </div>
        
        <div class="seccion">
            <p>Respetuoso saludo,</p>
            <p>Por medio de la presente, yo <strong>{rep_legal}</strong>, identificado(a) con cédula de ciudadanía No. 
            <strong>{rep_legal_cedula}</strong>, en nombre y representación de <strong>{nombre_proveedor}</strong>, 
            manifiesto que:</p>
        </div>
        
        <div class="seccion">
            <ul class="lista lista-numerada">
                <li>Acepto la comunicación de aceptación de oferta de fecha {formato_fecha(proceso.get('fecha_adjudicacion', ''))}.</li>
                <li>Me comprometo a ejecutar el objeto del contrato: <strong>{proceso.get('objeto_contrato', '')}</strong>.</li>
                <li>Me obligo a cumplir con las especificaciones técnicas, plazos y condiciones establecidas.</li>
                <li>Conozco y acepto las cláusulas del contrato a suscribir.</li>
            </ul>
        </div>
        
        <div class="seccion">
            <p><strong>MANIFIESTO BAJO LA GRAVEDAD DE JURAMENTO</strong> que la información suministrada es veraz y 
            que no me encuentro incurso en ninguna causal de inhabilidad o incompatibilidad para contratar con el Estado.</p>
        </div>
        
        <p style="margin-top:15px;">Atentamente,</p>
        
        {generar_firma_contratista(proveedor)}
    </body>
    </html>
    '''

# ==================== DICCIONARIO DE PLANTILLAS ====================
PLANTILLAS = {
    1: plantilla_estudios_previos,
    2: plantilla_resolucion_apertura,
    3: plantilla_invitacion_publica,
    4: plantilla_acta_apertura,
    5: plantilla_acta_evaluador,
    6: plantilla_presupuesto_oficial,
    7: plantilla_acta_recepcion_propuestas,
    8: plantilla_acta_cierre_sobres,
    9: plantilla_informe_ofertas,
    10: plantilla_evaluacion_resultados,
    11: plantilla_acta_observaciones,
    12: plantilla_respuesta_observaciones,
    13: plantilla_resolucion_adjudicacion,
    14: plantilla_comunicacion_aceptacion,
    15: plantilla_contrato,
    16: plantilla_anexo_especificaciones,
    17: plantilla_anexo_interventoria,
    18: plantilla_acta_inicio,
    19: plantilla_acta_finalizacion,
    20: plantilla_recibido_satisfaccion,
    21: plantilla_acta_liquidacion,
    22: plantilla_certificacion_experiencia,
    23: plantilla_declaracion_inhabilidades,
    24: plantilla_aceptacion_contrato,
}

def generar_html_formato(formato_id: int, proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> str:
    """Genera el HTML completo para un formato específico"""
    plantilla = PLANTILLAS.get(formato_id)
    if not plantilla:
        return f"<html><body><h1>Error: Formato {formato_id} no encontrado</h1></body></html>"
    
    return plantilla(proceso, entidad, proveedor or {}, items)
