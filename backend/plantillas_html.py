# Plantillas HTML para los 24 formatos de contratación pública
# Contenido completo basado en el documento Word original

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
    line-height: 1.5;
    color: #000;
    background: #fff;
    max-width: 216mm;
    margin: 0 auto;
}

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

.subtitulo {
    font-weight: bold;
    font-size: 11pt;
    margin: 15px 0 8px 0;
    text-transform: uppercase;
}

.seccion {
    margin: 15px 0;
    text-align: justify;
}

.seccion-titulo {
    font-weight: bold;
    font-size: 11pt;
    margin: 15px 0 8px 0;
    text-transform: uppercase;
    background: #f5f5f5;
    padding: 5px 10px;
    border-left: 4px solid #333;
}

p {
    margin: 8px 0;
    text-align: justify;
}

.tabla {
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0;
    font-size: 10pt;
}

.tabla th, .tabla td {
    border: 1px solid #000;
    padding: 6px 8px;
    text-align: left;
}

.tabla th {
    background: #e0e0e0;
    font-weight: bold;
}

.tabla-info {
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0;
}

.tabla-info td {
    padding: 4px 8px;
    border: 1px solid #000;
}

.tabla-info .label {
    font-weight: bold;
    width: 35%;
    background: #f5f5f5;
}

.lista {
    margin: 10px 0 10px 25px;
}

.lista li {
    margin: 5px 0;
    text-align: justify;
}

.lista-numerada {
    list-style-type: decimal;
}

.lista-alfabetica {
    list-style-type: lower-alpha;
}

.lista-vinetas {
    list-style-type: disc;
}

.firmas-container {
    display: flex;
    justify-content: space-between;
    margin-top: 50px;
    page-break-inside: avoid;
}

.firma-box {
    text-align: center;
    width: 45%;
}

.firma-linea {
    border-top: 1px solid #000;
    margin-top: 60px;
    padding-top: 5px;
}

.firma-nombre {
    font-weight: bold;
    margin-top: 5px;
}

.firma-cargo {
    font-size: 9pt;
}

.firma-unica {
    text-align: center;
    margin-top: 50px;
    page-break-inside: avoid;
}

.considerando {
    margin: 10px 0;
    padding-left: 20px;
}

.considerando p {
    margin: 8px 0;
}

.articulo {
    margin: 15px 0;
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

.paragrafo {
    margin: 10px 0 10px 20px;
    font-style: italic;
}

.texto-centrado {
    text-align: center;
}

.texto-derecha {
    text-align: right;
}

.negrita {
    font-weight: bold;
}

.espaciado {
    margin: 20px 0;
}

.caratula {
    margin: 15px 0;
    padding: 10px;
    border: 1px solid #000;
}

.caratula-titulo {
    font-weight: bold;
    font-size: 12pt;
    text-align: center;
    margin-bottom: 15px;
    text-transform: uppercase;
}
</style>
'''

def generar_encabezado(entidad: Dict, numero_proceso: str, titulo_formato: str, logo_entidad: str = None) -> str:
    """Genera el encabezado único que se repite en TODAS las páginas del documento"""
    logo_html = f'<img src="{logo_entidad}" class="logo" alt="Logo">' if logo_entidad else '<div style="width:70px;"></div>'
    
    return f'''
    <div class="encabezado-running">
        <div class="header-content">
            {logo_html}
            <div class="header-center">
                <h1>{entidad.get('nombre', '')}</h1>
                <div class="entidad-info">NIT: {entidad.get('nit', '')} - {entidad.get('municipio', '')}</div>
                <h2>{titulo_formato}</h2>
                <div class="proceso-num">No. {numero_proceso}</div>
            </div>
            {logo_html}
        </div>
    </div>
    '''

def generar_tabla_items(items: List[Dict]) -> str:
    """Genera tabla de items/productos"""
    if not items:
        return '<p><em>No hay items registrados</em></p>'
    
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
            <td style="text-align:center;">{item.get('unidad', 'Unidad')}</td>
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
                <th style="width:15%;">Valor Unitario</th>
                <th style="width:20%;">Valor Total</th>
            </tr>
        </thead>
        <tbody>
            {filas}
            <tr style="font-weight:bold; background:#f0f0f0;">
                <td colspan="5" style="text-align:right;">VALOR TOTAL:</td>
                <td style="text-align:right;">{formato_moneda(total)}</td>
            </tr>
        </tbody>
    </table>
    '''

def generar_firmas_rector(rector_nombre: str, rector_cedula: str, cargo: str = "Rector / Ordenador del Gasto") -> str:
    """Genera firma única del rector"""
    return f'''
    <div class="firma-unica">
        <div class="firma-linea">
            <div class="firma-nombre">{rector_nombre}</div>
            <div class="firma-cargo">C.C. {rector_cedula}</div>
            <div class="firma-cargo">{cargo}</div>
        </div>
    </div>
    '''

def generar_firmas_dobles(rector_nombre: str, rector_cedula: str, contratista_nombre: str, contratista_cedula: str, entidad_nombre: str, contratista_empresa: str = None, contratista_nit: str = None) -> str:
    """Genera firmas dobles para contratos"""
    empresa_info = ""
    if contratista_empresa:
        empresa_info = f'<div class="firma-cargo">{contratista_empresa}</div>'
        if contratista_nit:
            empresa_info += f'<div class="firma-cargo">NIT. {contratista_nit}</div>'
    
    return f'''
    <div class="firmas-container">
        <div class="firma-box">
            <div class="firma-linea">
                <div class="firma-nombre">{rector_nombre}</div>
                <div class="firma-cargo">C.C. {rector_cedula}</div>
                <div class="firma-cargo">Ordenador del Gasto</div>
                <div class="firma-cargo">{entidad_nombre}</div>
            </div>
        </div>
        <div class="firma-box">
            <div class="firma-linea">
                <div class="firma-nombre">{contratista_nombre}</div>
                <div class="firma-cargo">C.C. {contratista_cedula}</div>
                <div class="firma-cargo">Contratista</div>
                {empresa_info}
            </div>
        </div>
    </div>
    '''

def generar_caratula_contrato(proceso: Dict, entidad: Dict, proveedor: Dict) -> str:
    """Genera carátula de información del contrato"""
    return f'''
    <div class="caratula">
        <table class="tabla-info">
            <tr><td class="label">Número de Contrato:</td><td>Contrato No. {proceso.get('numero_proceso', '')}</td></tr>
            <tr><td class="label">Fecha del Contrato:</td><td>{formato_fecha(proceso.get('fecha_inicio_contrato', proceso.get('fecha_adjudicacion', '')))}</td></tr>
            <tr><td class="label">Contratante:</td><td>{entidad.get('nombre', '')}</td></tr>
            <tr><td class="label">NIT:</td><td>{entidad.get('nit', '')}</td></tr>
            <tr><td class="label">Rector / Ordenador del Gasto:</td><td>{entidad.get('rector_nombre', '')}</td></tr>
            <tr><td class="label">Identificación:</td><td>C.C. {entidad.get('rector_cedula', '')}</td></tr>
            <tr><td class="label">Nombre del Contratista:</td><td>{proveedor.get('nombre', proveedor.get('razon_social', ''))}</td></tr>
            <tr><td class="label">Identificación Contratista:</td><td>C.C. {proveedor.get('cedula', proveedor.get('representante_legal_cedula', ''))}</td></tr>
            <tr><td class="label">Razón Social:</td><td>{proveedor.get('razon_social', 'N/A')}</td></tr>
            <tr><td class="label">NIT Empresa:</td><td>{proveedor.get('identificacion', 'N/A')}</td></tr>
            <tr><td class="label">Objeto:</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
            <tr><td class="label">Tipo de Contrato:</td><td>{proceso.get('tipo_contrato', 'Suministro')}</td></tr>
            <tr><td class="label">Valor:</td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))}</td></tr>
            <tr><td class="label">CDP No.:</td><td>No. {proceso.get('cdp_numero', '')}</td></tr>
            <tr><td class="label">RCP No.:</td><td>No. {proceso.get('rcp_numero', proceso.get('cdp_numero', ''))}</td></tr>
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
            <p class="texto-centrado"><strong>Proceso de Selección para régimen especial de contratación, para procesos con monto inferior a los 20 SMMLV, SEGÚN EL Art.13 de la Ley 715 de 2001 y con fundamento en el reglamento interno de contratación de la entidad, según lo establecido en el Numeral 6k del Art.2.3.1.6.3.5 del Decreto 1075 de 2015.</strong></p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">1. DEFINICIÓN DE LA NECESIDAD QUE LA INSTITUCIÓN EDUCATIVA PRETENDE SATISFACER CON LA CONTRATACIÓN</div>
            <p>El desarrollo del proceso enseñanza-aprendizaje en la <strong>{entidad.get('nombre', '')}</strong>, requiere de las condiciones ambientales mínimas que permitan el bienestar de los niños, niñas y adolescentes. Dichas condiciones están enmarcadas en un conjunto de situaciones y dispositivos relacionados con la convivencia escolar, los espacios físicos, la infraestructura y la dotación; los cuales, sin duda, se convierten en agentes que benefician u obstaculizan la labor pedagógica. Un ambiente escolar adecuado contribuye al logro de los objetivos y metas del Proyecto Educativo Institucional.</p>
            
            <table class="tabla-info" style="margin-top:15px;">
                <tr><td class="label">Concepto</td><td class="label">Detalle</td></tr>
                <tr><td>Entidad Contratante</td><td>{entidad.get('nombre', '')}</td></tr>
                <tr><td>NIT</td><td>{entidad.get('nit', '')}</td></tr>
                <tr><td>Objeto del Contrato</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td>Tipo de Contrato</td><td>Contrato de {proceso.get('tipo_contrato', 'Suministro')}</td></tr>
                <tr><td>Valor Presupuestado</td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))})</td></tr>
                <tr><td>CDP No.</td><td>{proceso.get('cdp_numero', '')}</td></tr>
                <tr><td>Ordenador del Gasto</td><td>{entidad.get('rector_nombre', '')}</td></tr>
                <tr><td>Identificación</td><td>C.C. {entidad.get('rector_cedula', '')}</td></tr>
                <tr><td>Vigencia</td><td>{proceso.get('vigencia', '')}</td></tr>
                <tr><td>Lugar</td><td>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}</td></tr>
            </table>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">2. DESCRIPCIÓN DEL OBJETO A CONTRATAR, ESPECIFICACIONES ESENCIALES E IDENTIFICACIÓN DEL CONTRATO A CELEBRAR</div>
            <p>{proceso.get('objeto_contrato', '')}</p>
            
            <div class="subtitulo">2.1 Especificaciones Esenciales</div>
            
            <div class="subtitulo">2.1.1 Plazo del contrato</div>
            <p>El plazo de la ejecución del presente contrato que será suscrito una vez se termine el proceso de selección, se ejecutará tal como se detalla en la tabla descriptiva adjunta con el cumplimiento estricto de las fechas de inicio y terminación y las correspondientes suscripciones de las actas de inicio, terminación, liquidación y recibo a satisfacción.</p>
            
            <table class="tabla-info">
                <tr><td class="label">Plazo de Ejecución del Contrato</td><td>({proceso.get('plazo_dias', 0)}) {numero_a_letras(proceso.get('plazo_dias', 0)).replace(' PESOS M/CTE', '')} días calendario</td></tr>
                <tr><td class="label">Fecha de Inicio del contrato</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td class="label">Fecha de Finalización del contrato</td><td>{formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
            </table>
            
            <div class="subtitulo">2.1.2 Lugar de prestación del servicio</div>
            <p>El contratista que preste el servicio debe garantizar su entrega en las cantidades que le informe el supervisor del contrato y en la sede principal de la <strong>{entidad.get('nombre', '')}</strong> en la {entidad.get('direccion', '')}, {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">3. ANÁLISIS QUE SOPORTA EL VALOR ESTIMADO DEL CONTRATO</div>
            <p>Esta necesidad se encuentra prevista y detallada en el Plan de Compras y en los rubros del presupuesto que acompañan el manual de contratación de la Institución Educativa, soportado por el respectivo Certificado de Disponibilidad Presupuestal. Las especificaciones técnicas se encuentran detalladas en las definidas por el fabricante, conforme a las normas para cada producto, garantizando su calidad e inocuidad y en general teniendo especial atención a los datos y especificaciones detalladas a continuación.</p>
            <p>El análisis técnico lo constituye la descripción detallada, la cantidad y presentación de cada bien a adquirir.</p>
            
            {generar_tabla_items(items)}
        </div>

        <div class="seccion">
            <div class="seccion-titulo">4. FUNDAMENTOS JURÍDICOS</div>
            <p>La <strong>{entidad.get('nombre', '')}</strong> es un establecimiento educativo de carácter oficial identificada con el {entidad.get('nit', '')} y el código DANE {entidad.get('codigo_dane', '')}, cuyas funciones de contratación están regidas por los Artículos 11 y 13 de la Ley 715 de 2001, y las definidas por nuestro reglamento interno de contratación pública según lo establecido en el artículo 2.3.1.6.3.5 del Decreto 1075 de 2015 en concordancia con lo establecido en la ley 1150 de 2007 modificado por el art.53 de la ley 2195 del 18 de enero de 2022.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">5. GARANTÍAS</div>
            <p>Por la naturaleza del presente contrato, las garantías que serán vinculadas a la adquisición de los materiales y elementos objeto del presente contrato, se da garantía de seis meses hacia la entrega a satisfacción de la referencia, cantidad, marca y especificaciones del producto entregado y servicio prestado según el objeto de contratación con la institución educativa de acuerdo a la propuesta económica y otorga la garantía cuando así fuese necesario por defectos de calidad del producto y deficiencias en el servicio prestado.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">6. FUNDAMENTOS QUE SOPORTAN LA MODALIDAD DE SELECCIÓN QUE SE UTILIZARÁ EN EL PROCESO</div>
            
            <div class="subtitulo">6.1 Modalidad de contratación</div>
            <p>Se trata de un proceso de contratación realizado de conformidad con la reglamentación expedida por el Consejo Directivo mediante la elaboración de Manual de contratación de la entidad para la presente vigencia, con el acta y Acuerdo firmados por la mayoría de los integrantes del consejo directivo.</p>
            <p>Para los casos en los que las compras de bienes y servicios no superen los 20 SMMLV, se adopta el sistema de Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015, acatando los requerimientos normativos definidos en el reglamento de contratación por el consejo directivo de la institución educativa.</p>
            <p>En resumen la entidad podrá realizar cualquier proceso de contratación de cuantía inferior a los 20 SMMLV mediante oferta pública a través de la cartelera institucional página web de la entidad y/o mediante invitación directa con los proveedores de la localidad y en todo caso podrá realizarlo por autonomía administrativa a través de la plataforma de Colombia Compra Eficiente Secop II.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">7. ANÁLISIS TÉCNICO Y ECONÓMICO QUE SOPORTA EL VALOR ESTIMADO DEL CONTRATO</div>
            <p>Con el fin de adquirir los elementos descritos en el objeto de la convocatoria, se analizarán las cotizaciones en los aspectos técnicos vigentes en el mercado y comercialmente accesibles, pero siempre y cuando los proveedores cumplan los requisitos legales de contratación pública y los requerimientos técnicos detallados en el numeral 3 del presente documento.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">8. REQUISITOS HABILITANTES</div>
            <p>Los oferentes tendrán presente la presentación de ofertas únicamente por el mismo medio de oferta pública utilizado por la entidad, es decir, si es Secop II el medio utilizado por la entidad, entonces el proveedor deberá presentarse únicamente a través de dicha plataforma o si es por cartelera y pagina institucional se recibirán las ofertas a través del correo de la entidad. Es importante que el oferente o proveedor interesado en presentar sus propuestas, revise con detenimiento los documentos habilitantes en función del tipo de personal con la cual se pretenda presentar al proceso de selección y que se detalla a continuación.</p>
            
            <ul class="lista lista-vinetas">
                <li>Propuesta debidamente firmada con los datos del proponente en forma electrónica y/o papel membrete de la empresa.</li>
                <li>Relación de productos ofrecidos con valor unitario y valor total, relacionando el IVA.</li>
                <li>Adjuntar con la oferta como mínimo Rut, documento de identidad de la persona natural y el registro mercantil.</li>
                <li>Adjuntar sin falta y por escrito la garantía ofrecida en los mismos términos definidos por la entidad en el numeral 5 del presente documento.</li>
            </ul>
            
            <div class="subtitulo">8.1 Personas Naturales</div>
            <ul class="lista lista-vinetas">
                <li>Cédula de ciudadanía</li>
                <li>RUT</li>
                <li>Registro Mercantil (No requerido para la prestación de servicios)</li>
                <li>Factura de Venta o cuenta de Cobro</li>
                <li>Cotización del bien o servicio / Oferta pública</li>
                <li>Garantías con detalle de tiempo y condiciones</li>
                <li>Afiliación y pago a los tres sistemas en seguridad social (Salud, Pensión y ARL) (Art 1273 de 2018)</li>
                <li>Certificado de antecedentes fiscales (Contraloría)</li>
                <li>Certificado de antecedentes disciplinarios (Procuraduría)</li>
                <li>Certificado de antecedentes Judiciales (Policía)</li>
                <li>Certificado de Medidas Correctivas (Policía)</li>
                <li>Certificado de antecedentes por delitos sexuales con menores de 18 años</li>
                <li>Certificado del Registro de Deudores Alimenticios Morosos</li>
                <li>Certificado de experiencia en contratación pública</li>
                <li>Certificado de Cuenta Bancaria</li>
                <li>Hoja de vida para los prestadores de servicios en el formato determinado en www.funcionpublica.gov.co</li>
            </ul>
            
            <div class="subtitulo">8.2 Personas Jurídicas</div>
            <ul class="lista lista-vinetas">
                <li>Certificado de Existencia y representación legal renovado para la vigencia</li>
                <li>RUT del Representante Legal y de la Sociedad</li>
                <li>Factura de Venta o cuenta de Cobro</li>
                <li>Cotización del bien o servicio / Oferta pública</li>
                <li>Garantías</li>
                <li>Afiliación y pago a los tres sistemas en seguridad social (Salud, Pensión y ARL) (Art 1273 de 2018)</li>
                <li>Certificado de antecedentes fiscales (Contraloría)</li>
                <li>Certificado de antecedentes disciplinarios (Procuraduría)</li>
                <li>Certificado de antecedentes Judiciales (Policía)</li>
                <li>Certificado de Medidas Correctivas (Policía)</li>
                <li>Certificado de antecedentes por delitos sexuales con menores de 18 años</li>
                <li>Certificado del Registro de Deudores Alimenticios Morosos</li>
                <li>Certificado de experiencia en contratación pública</li>
                <li>Certificado de cuenta Bancaria</li>
                <li>Hoja de vida para personas jurídicas para los prestadores de servicios en el formato determinado en www.funcionpublica.gov.co</li>
            </ul>
            
            <div class="subtitulo">8.3 Otros Requisitos Según la actividad económica</div>
            <ul class="lista lista-vinetas">
                <li>Certificado de Manipulación de Alimentos</li>
                <li>Certificado de Manejo de Alturas</li>
                <li>Certificado de antecedentes Disciplinarios Contador Público Titulado</li>
                <li>Certificado de antecedentes disciplinarios para empresas de asesoramiento contable</li>
                <li>Certificado de antecedentes Disciplinarios Abogado</li>
                <li>Registro ante las MINTIC únicamente para todas las personas que provean o vayan a proveer redes o servicios de telecomunicaciones</li>
                <li>Tarjeta profesional del consejo nacional de electricistas</li>
                <li>Diploma como oficial de construcción</li>
                <li>Diploma y acta de grado para los profesores de música para bandas musicales o marciales</li>
            </ul>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">9. EVALUACIÓN DE LAS PROPUESTAS Y ADJUDICACIÓN DEL CONTRATO</div>
            <p>La institución educativa se ajustará al calendario definido en el cronograma de evaluación de propuestas y que se encuentra detallado a continuación y tendrá como criterios de evaluación de propuestas los siguientes porcentajes.</p>
            
            <div class="subtitulo">a. Criterios de evaluación de propuestas</div>
            <table class="tabla">
                <tr><th>Criterio</th><th>Porcentaje</th></tr>
                <tr><td>El precio de la propuesta más Favorable</td><td>50%</td></tr>
                <tr><td>Cumplimiento en Documentación Legal</td><td>40%</td></tr>
                <tr><td>Garantía y respaldo por Escrito</td><td>10%</td></tr>
            </table>
            <p>La valoración se hará en una escala de 1 – 5 puntos, en cada uno de los criterios. La propuesta que obtenga el mayor valor en la valoración total será a quien se adjudique el contrato.</p>
            
            <div class="subtitulo">b. Cronograma de evaluación de propuestas</div>
            <table class="tabla">
                <tr>
                    <th>Item</th>
                    <th>Actividad</th>
                    <th>Fecha</th>
                </tr>
                <tr><td>1</td><td>Estudios Previos</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>2</td><td>Resolución Rectoral Apertura</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>3</td><td>Invitación Pública</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>4</td><td>Apertura del proceso</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>5</td><td>Designación del evaluador</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>6</td><td>Presupuesto oficial</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>7</td><td>Recepción de propuestas</td><td>Hasta {formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td>8</td><td>Cierre de invitación y Apertura de sobres</td><td>{formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td>9</td><td>Informe de Recepción de ofertas</td><td>{formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td>10</td><td>Evaluación y Publicación del informe</td><td>{formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td>11</td><td>Recepción de observaciones</td><td>{formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td>12</td><td>Respuesta a observaciones</td><td>{formato_fecha(proceso.get('fecha_adjudicacion', proceso.get('fecha_cierre', '')))}</td></tr>
                <tr><td>13</td><td>Adjudicación o Declaratoria Desierta</td><td>{formato_fecha(proceso.get('fecha_adjudicacion', ''))}</td></tr>
                <tr><td>14</td><td>Comunicación de aceptación de la oferta</td><td>{formato_fecha(proceso.get('fecha_adjudicacion', ''))}</td></tr>
                <tr><td>15</td><td>Suscripción del Contrato y actas</td><td>{formato_fecha(proceso.get('fecha_inicio_contrato', ''))}</td></tr>
            </table>
            
            <div class="subtitulo">c. Rechazo y Eliminación de Propuestas</div>
            <p>Serán eliminadas, sin que haya lugar a su evaluación las propuestas presentadas, en cualquiera de los siguientes casos:</p>
            <ul class="lista lista-vinetas">
                <li>Cuando el proponente no acredite los requisitos y calidades de participación establecidos.</li>
                <li>Cuando no se cumpla con alguna de las Especificaciones Técnicas.</li>
                <li>Cuando no se presenten los documentos subsanables requeridos por parte de la Institución, dentro del plazo otorgado para el efecto.</li>
                <li>Cuando el objeto social o actividad mercantil del proponente no corresponda a lo requerido por la Institución, exigencia que aplica a cada uno de los integrantes de Consorcios, Uniones Temporales u otra forma de asociación.</li>
                <li>Si luego de evaluadas las propuestas, se encuentra contradicción entre los documentos aportados en la propuesta o entre ésta y lo confrontado con la realidad.</li>
            </ul>
        </div>

        <div class="seccion">
            <p>En concordancia con el art.2.2.1.1.2.1.2 del decreto 1082 de 2015, el presente aviso de convocatoria no se encuentra cobijada por ningún acuerdo comercial y adicionalmente es susceptible de ser limitada a Mipymes, ya que por los montos con los cuales se pretende afectar el presupuesto en la presente convocatoria, es posible la presentación exclusiva de este tipo de entidades.</p>
        </div>

        <div class="espaciado">
            <p>Cordialmente,</p>
        </div>
        
        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto')}
        
        <p class="texto-centrado" style="margin-top:10px;">{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}</p>
        <p class="texto-centrado">{formato_fecha(proceso.get('fecha_apertura', ''))}</p>
        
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
        
        <div class="seccion texto-centrado">
            <p><strong>Por medio del cual se ordena la apertura del proceso de oferta pública, cuyo objeto consiste en: {proceso.get('objeto_contrato', '')}</strong></p>
        </div>

        <div class="seccion">
            <p><strong>{entidad.get('rector_nombre', '')}</strong>, mayor de edad, residenciado(a) en este municipio de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, en mi calidad de Ordenador del Gasto de la <strong>{entidad.get('nombre', '')}</strong>, en ejercicio de las atribuciones conferidas en la Constitución Nacional, la ley 80 de 1993, la Ley 1150 de 2007, el Decreto 1082 de 2015, en desarrollo de las funciones administrativas y legales establecidas en el artículo 2.3.1.6.3.6 del decreto 1075 de 2015 y en la ley 715 de 2001.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO</div>
            <div class="considerando">
                <p>Que la <strong>{entidad.get('nombre', '')}</strong>, está interesada en adelantar el proceso de No. {proceso.get('numero_proceso', '')}, de acuerdo a la necesidad reportada en los documentos previos.</p>
                <p>Que los documentos y condiciones requeridos para tal fin de {entidad.get('nombre', '')} pueden ser consultados en la página web, en Secop II y en la cartelera de la entidad.</p>
                <p>Que el valor del presupuesto oficial es de <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong> y valor en letras de ({numero_a_letras(proceso.get('valor_presupuestado', 0))}).</p>
                <p>Que para adelantar el presente proceso de selección se cuenta con la respectiva apropiación presupuestal con el CDP No. {proceso.get('cdp_numero', '')}.</p>
                <p>Que dentro del término legal NO se recibieron manifestaciones de interés en limitar la convocatoria a MYPIMES, el presente proceso no limitará su participación a MYPIMES, de acuerdo con lo previsto en el artículo 2.2.1.1.2.1.2 del decreto 1082 de 2015.</p>
                <p>Que en virtud de lo expuesto,</p>
            </div>
        </div>

        <div class="seccion texto-centrado">
            <p><strong>RESUELVE</strong></p>
        </div>

        <div class="seccion">
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO PRIMERO:</span> ORDENAR la apertura del proceso Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015, cuyo objeto es Contrato de {proceso.get('tipo_contrato', 'Suministro')}.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO SEGUNDO:</span> Desarrollar el presente proceso de selección mediante el cronograma que ya se encuentra publicado en el aviso de convocatoria.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO TERCERO:</span> Convocar e invitar a la comunidad en general a realizar todos los procesos de veeduría ciudadana que consideren necesario.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO CUARTO:</span> Ratificar la publicación del pliego de condiciones definitivo, el cual hace parte integral de esta resolución.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO QUINTO:</span> La presente Resolución rige a partir de la fecha de expedición.</p>
            </div>
        </div>

        <div class="seccion texto-centrado">
            <p><strong>PUBLÍQUESE Y CÚMPLASE,</strong></p>
            <p>Dada en {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, el día {formato_fecha(proceso.get('fecha_apertura', ''))}.</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Rector')}
        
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
        
        <div class="seccion">
            <table class="tabla-info">
                <tr><td class="label">OBJETO:</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td class="label">MODALIDAD DE SELECCIÓN:</td><td>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015.</td></tr>
                <tr><td class="label">CONSULTA DEL PLIEGO:</td><td>Se pueden consultar en la página web, secop II y en la cartelera de la entidad.</td></tr>
            </table>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">PRESUPUESTO</div>
            <p>El presupuesto oficial para esta contratación corresponde a la suma <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong> y valor en letras ({numero_a_letras(proceso.get('valor_presupuestado', 0))}). Este valor incluye todos los gastos en que deba incurrir el contratista para el cumplimiento del objeto del presente proceso de selección y el pago de los impuestos y descuentos de ley a que haya lugar.</p>
            <p>El gasto relacionado para la contratación objeto del presente documento, se realizará con cargo al presupuesto de la {entidad.get('nombre', '')}, el cual se encuentra respaldado con los siguientes documentos de Disponibilidad Presupuestal:</p>
            <ul class="lista lista-vinetas">
                <li>Disponibilidad Presupuestal No. {proceso.get('cdp_numero', '')} por Valor: {formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))}).</li>
            </ul>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">DATOS DE LA ENTIDAD</div>
            <p>La Entidad se encuentra ubicada en la {entidad.get('direccion', '')}, Correo electrónico {entidad.get('correo', '')}.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">PLAZO DEL CONTRATO</div>
            <p>El plazo definido para la ejecución del presente contrato será de ({proceso.get('plazo_dias', 0)}) días calendario, contados a partir de la respectiva acta de inicio.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CRITERIOS HABILITANTES</div>
            <p>Capacidad técnica, capacidad legal, menor precio ofrecido conservando los límites superiores e inferiores, en los términos de la propuesta ofertada y la primera oferta recibida.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CRITERIO DE SELECCIÓN</div>
            <p>Factor Económico, Factor Técnico y capacidad legal debidamente soportadas por escrito.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CONVOCATORIA A LAS VEEDURÍAS CIUDADANAS</div>
            <p>Para garantizar la participación ciudadana y mediante este aviso se convoca a las veedurías ciudadanas que estén interesadas en participar en el proceso.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">LIMITACIÓN A MIPYMES</div>
            <p>Si aplica.</p>
        </div>

        <div class="seccion">
            <p>De igual manera el pliego de condiciones definitivo y demás documentos que se generen durante el proceso de selección, podrán ser consultados en la página web y en la cartelera institucional.</p>
        </div>

        <div class="seccion">
            <p>Dado en la ciudad de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')} con fecha de {formato_fecha(proceso.get('fecha_apertura', ''))}.</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Rector')}
        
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
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE APERTURA DEL PROCESO', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <table class="tabla-info">
                <tr><td class="label">PROCESO:</td><td>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015.</td></tr>
                <tr><td class="label">Objeto:</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
            </table>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO</div>
            <p>En la ciudad de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, el día {formato_fecha(proceso.get('fecha_apertura', ''))}, siendo las 5 pm, de acuerdo a la hora legal colombiana, en las instalaciones de {entidad.get('nombre', '')}, se procede a la apertura de los sobres que contienen los requisitos habilitantes de la convocatoria para presentar propuestas en el PROCESO Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015. No. {proceso.get('numero_proceso', '')}, cuyo objeto es: Contrato de {proceso.get('tipo_contrato', 'Suministro')}.</p>
        </div>

        <div class="seccion">
            <p>Siendo las 5 pm, se da por terminado el presente acto de apertura y en constancia se firma por quienes intervinieron el día {formato_fecha(proceso.get('fecha_apertura', ''))}.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 5: ACTA DESIGNACIÓN DEL EVALUADOR ====================
def plantilla_acta_evaluador(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta Designación Evaluador - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE DESIGNACIÓN DEL EVALUADOR EN EL PROCESO', entidad.get('logo_entidad'))}
        
        <div class="seccion texto-centrado">
            <p><strong>EL CONSEJO DIRECTIVO DE LA {entidad.get('nombre', '').upper()}</strong></p>
            <p>En uso de sus facultades legales, conferidas en la ley 715 de 2001, en su reglamento interno y en especial las conferidas en el art.2.3.1.6.3.5 del decreto 1075 de 2015.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO</div>
            <div class="considerando">
                <p>Que con el ánimo de brindarle mayor transparencia, economía, igualdad, moralidad, imparcialidad y responsabilidad al presente proceso de selección, se requiere del nombramiento del respectivo evaluador sin perjuicio de las funciones que tiene el consejo directivo definidas en el Numeral 6 de decreto 2.3.1.6.3.5 del decreto 1075 de 2015.</p>
                <p>Que según lo establecido en el literal c del artículo 3 del Reglamento de Contratación aprobado por la entidad para la presente vigencia, el consejo directivo autoriza al ordenador del gasto para desempeñar el cargo de Evaluador en todos los procesos de contratación de bienes y servicios que se requieran en la entidad.</p>
            </div>
        </div>

        <div class="seccion texto-centrado">
            <p><strong>RESUELVE</strong></p>
        </div>

        <div class="seccion">
            <div class="articulo">
                <p><span class="articulo-titulo">PRIMERO:</span> Designar como evaluador para el proceso de selección al profesional <strong>{proceso.get('evaluador_nombre', entidad.get('rector_nombre', ''))}</strong> identificado(a) con C.C. {proceso.get('evaluador_cedula', entidad.get('rector_cedula', ''))}, ordenador del gasto de la entidad.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">SEGUNDO:</span> Notifíquese mediante cartelera institucional y en la página web de la entidad, el día {formato_fecha(proceso.get('fecha_apertura', ''))}, en {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}.</p>
            </div>
        </div>

        <div class="espaciado">
            <p class="texto-centrado"><strong>Consejo Directivo</strong></p>
            <p class="texto-centrado">{entidad.get('nombre', '')}</p>
        </div>
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 6: PRESUPUESTO OFICIAL ====================
def plantilla_presupuesto_oficial(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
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
            <table class="tabla-info">
                <tr><td class="label">Objeto del Contrato:</td><td>{proceso.get('objeto_contrato', '').upper()}</td></tr>
                <tr><td class="label">Tipo de Contratación:</td><td>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015.</td></tr>
            </table>
        </div>

        <div class="seccion">
            <table class="tabla">
                <tr>
                    <th>Rubro Presupuestal</th>
                    <th>Rubro</th>
                    <th>Fuente</th>
                    <th>Valor</th>
                </tr>
                <tr>
                    <td>{proceso.get('rubro_presupuestal', '2.1.2.02.02.008')}</td>
                    <td>Materiales y Suministros</td>
                    <td>{proceso.get('fuente_recursos', 'Recursos de gratuidad')}</td>
                    <td style="text-align:right;">{formato_moneda(proceso.get('valor_presupuestado', 0))}</td>
                </tr>
                <tr style="font-weight:bold; background:#f0f0f0;">
                    <td colspan="3" style="text-align:right;">Disponibilidad Total</td>
                    <td style="text-align:right;">{formato_moneda(proceso.get('valor_presupuestado', 0))}</td>
                </tr>
            </table>
        </div>

        <div class="seccion">
            <p><strong>Costo del Plan de Adquisiciones:</strong> {numero_a_letras(proceso.get('valor_presupuestado', 0))} ({formato_moneda(proceso.get('valor_presupuestado', 0))})</p>
            <p><strong>Certificado de Disponibilidad presupuestal No.</strong> {proceso.get('cdp_numero', '')}</p>
        </div>

        <div class="seccion">
            <p>Se firma para su publicación y en constancia se firma por quienes intervinieron el proceso con fecha del día {formato_fecha(proceso.get('fecha_apertura', ''))}.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 7: ACTA INICIO RECEPCIÓN PROPUESTAS ====================
def plantilla_acta_recepcion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta Recepción Propuestas - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE INICIO PARA RECEPCIÓN DE PROPUESTAS', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <table class="tabla-info">
                <tr><td class="label">PROCESO:</td><td>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015.</td></tr>
                <tr><td class="label">Objeto:</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
            </table>
        </div>

        <div class="seccion">
            <p>En la ciudad de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, el día {formato_fecha(proceso.get('fecha_apertura', ''))}, siendo las 8 am, de acuerdo a la hora legal colombiana, en las instalaciones de {entidad.get('nombre', '')}, se procede a la apertura de recepción de los sobres que contienen los requisitos habilitantes de la convocatoria para presentar propuestas en el PROCESO Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015. No. {proceso.get('numero_proceso', '')}, cuyo objeto es: Contrato de {proceso.get('tipo_contrato', 'Suministro')}.</p>
        </div>

        <div class="seccion">
            <p>Se firma para su publicación y en constancia se firma por quienes intervinieron el proceso con fecha del día {formato_fecha(proceso.get('fecha_apertura', ''))}.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 8: ACTA CIERRE Y APERTURA DE SOBRES ====================
def plantilla_acta_cierre(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    # Generar tabla de ofertas si hay
    ofertas_html = ''
    if proceso.get('ofertas'):
        ofertas_html = '''
        <table class="tabla">
            <tr>
                <th>PROPONENTE</th>
                <th>IDENTIFICACIÓN</th>
                <th>VALOR DE LA PROPUESTA</th>
            </tr>
        '''
        for oferta in proceso.get('ofertas', []):
            ofertas_html += f'''
            <tr>
                <td>{oferta.get('proveedor_nombre', '')}</td>
                <td>{oferta.get('proveedor_documento', '')}</td>
                <td style="text-align:right;">{formato_moneda(oferta.get('valor_ofertado', 0))}</td>
            </tr>
            '''
        ofertas_html += '</table>'
    else:
        ofertas_html = '<p><em>Pendiente de registrar ofertas recibidas</em></p>'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta Cierre y Apertura - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE CIERRE Y APERTURA DE SOBRES', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <table class="tabla-info">
                <tr><td class="label">PROCESO:</td><td>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015.</td></tr>
                <tr><td class="label">Objeto:</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
            </table>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO</div>
            <p>En la ciudad de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, el día {formato_fecha(proceso.get('fecha_cierre', ''))}, siendo las 5 pm, de acuerdo a la hora legal colombiana, en las instalaciones de {entidad.get('nombre', '')}, se procede a la apertura de los sobres que contienen los requisitos habilitantes de la convocatoria para presentar propuestas en el PROCESO No. {proceso.get('numero_proceso', '')}, cuyo objeto es: Contrato de {proceso.get('tipo_contrato', 'Suministro')}.</p>
        </div>

        <div class="seccion">
            <p><strong>Estando presentes por parte de la entidad:</strong></p>
            <table class="tabla">
                <tr><th>Nombre</th><th>Cargo</th></tr>
                <tr><td>{entidad.get('rector_nombre', '')}</td><td>Ordenador del Gasto</td></tr>
            </table>
        </div>

        <div class="seccion">
            <p><strong>Se procede a realizar la identificación y revisión de las propuestas recibidas:</strong></p>
            {ofertas_html}
        </div>

        <div class="seccion">
            <p>Siendo las 5:30 pm, se da por terminado el presente acto y en constancia se firma por quienes intervinieron el día {formato_fecha(proceso.get('fecha_cierre', ''))}.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 9: INFORME RECEPCIÓN DE OFERTAS ====================
def plantilla_informe_ofertas(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    # Generar tabla de ofertas
    ofertas_html = ''
    if proceso.get('ofertas'):
        ofertas_html = '''
        <table class="tabla">
            <tr>
                <th>No.</th>
                <th>PROPONENTE</th>
                <th>IDENTIFICACIÓN</th>
                <th>VALOR DE LA PROPUESTA</th>
            </tr>
        '''
        for i, oferta in enumerate(proceso.get('ofertas', []), 1):
            ofertas_html += f'''
            <tr>
                <td>{i}</td>
                <td>{oferta.get('proveedor_nombre', '')}</td>
                <td>{oferta.get('proveedor_documento', '')}</td>
                <td style="text-align:right;">{formato_moneda(oferta.get('valor_ofertado', 0))}</td>
            </tr>
            '''
        ofertas_html += '</table>'
    else:
        ofertas_html = '<p><em>Pendiente de registrar ofertas recibidas</em></p>'
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Informe Recepción Ofertas - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'INFORME DE RECEPCIÓN DE OFERTAS', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <p><strong>Señores</strong><br>
Consejo Directivo<br>
{entidad.get('nombre', '')}</p>
        </div>

        <div class="seccion">
            <p>El ordenador del gasto se permite presentar el siguiente informe de recepción de ofertas al proceso Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015. No. {proceso.get('numero_proceso', '')}, cuyo objeto es Contrato de {proceso.get('tipo_contrato', 'Suministro')}.</p>
        </div>

        <div class="seccion">
            <p><strong>En el proceso de selección se recibieron las siguientes ofertas:</strong></p>
            {ofertas_html}
        </div>

        <div class="seccion">
            <p>Dado en {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_cierre', ''))}.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto')}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 10: EVALUACIÓN Y PUBLICACIÓN DE RESULTADOS ====================
def plantilla_evaluacion_resultados(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    # Generar tabla de evaluación
    ofertas = proceso.get('ofertas', [])
    evaluacion_html = ''
    cumplimiento_html = ''
    
    if ofertas:
        # Tabla de propuestas
        evaluacion_html = '''
        <table class="tabla">
            <tr>
                <th>No.</th>
                <th>PROPONENTE</th>
                <th>IDENTIFICACIÓN</th>
                <th>VALOR DE LA PROPUESTA</th>
            </tr>
        '''
        for i, oferta in enumerate(ofertas, 1):
            evaluacion_html += f'''
            <tr>
                <td>{i}</td>
                <td>{oferta.get('proveedor_nombre', '')}</td>
                <td>{oferta.get('proveedor_documento', '')}</td>
                <td style="text-align:right;">{formato_moneda(oferta.get('valor_ofertado', 0))}</td>
            </tr>
            '''
        evaluacion_html += '</table>'
        
        # Tabla de evaluación por factores
        evaluacion_html += '''
        <div class="subtitulo">Evaluación de Propuestas</div>
        <table class="tabla">
            <tr>
                <th>Factor</th>
        '''
        for i in range(len(ofertas)):
            evaluacion_html += f'<th>Proponente {i+1}</th>'
        evaluacion_html += '</tr>'
        
        # Agregar filas de evaluación
        factores = [
            ('Factor Económico', '50%'),
            ('Factor de Cumplimiento legal', '40%'),
            ('Factor de Garantía', '10%'),
            ('Calificación', '100%')
        ]
        for factor, valor in factores:
            evaluacion_html += f'<tr><td>{factor}</td>'
            for j, oferta in enumerate(ofertas):
                if j == 0:
                    evaluacion_html += f'<td style="text-align:center;">{valor}</td>'
                else:
                    evaluacion_html += '<td style="text-align:center;">0%</td>'
            evaluacion_html += '</tr>'
        evaluacion_html += '</table>'
        
        # Tabla de cumplimiento de documentos
        cumplimiento_html = '''
        <div class="subtitulo">Cumplimientos de Documentos Habilitantes</div>
        <table class="tabla">
            <tr>
                <th>Item</th>
                <th>Documento</th>
        '''
        for i in range(len(ofertas)):
            cumplimiento_html += f'<th>Proponente {i+1}</th>'
        cumplimiento_html += '</tr>'
        
        documentos = [
            'Propuesta debidamente firmada con datos del proponente',
            'Documento de identidad',
            'Registro Mercantil o Certificado de existencia',
            'Copia de RUT',
            'Certificado de antecedentes fiscales (Contraloría)',
            'Certificado de antecedentes disciplinarios (Procuraduría)',
            'Certificado de antecedentes judiciales (Policía)',
            'Certificado de Medidas correctivas',
            'Certificado de antecedentes por delitos sexuales',
            'Afiliación y pago seguridad social',
            'Certificado de experiencia en contratación pública',
            'Garantía por escrito',
            'Hoja de vida formato función pública',
            'Certificado de cuenta bancaria'
        ]
        
        for idx, doc in enumerate(documentos, 1):
            cumplimiento_html += f'<tr><td>{idx}</td><td>{doc}</td>'
            for j, oferta in enumerate(ofertas):
                estado = 'Cumple' if oferta.get('cumple_requisitos', True) else 'No cumple'
                cumplimiento_html += f'<td style="text-align:center;">{estado}</td>'
            cumplimiento_html += '</tr>'
        cumplimiento_html += '</table>'
    else:
        evaluacion_html = '<p><em>Pendiente de registrar ofertas para evaluación</em></p>'
    
    # Determinar ganador
    ganador_nombre = ''
    ganador_id = ''
    ganador_valor = 0
    if ofertas:
        ganador = ofertas[0]  # Asumimos que la primera es la ganadora
        ganador_nombre = ganador.get('proveedor_nombre', '')
        ganador_id = ganador.get('proveedor_documento', '')
        ganador_valor = ganador.get('valor_ofertado', 0)
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Evaluación de Resultados - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'EVALUACIÓN Y PUBLICACIÓN DEL INFORME DE RESULTADOS', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <p><strong>Señores</strong><br>
Consejo Directivo<br>
{entidad.get('nombre', '')}</p>
        </div>

        <div class="seccion">
            <p>El ordenador del gasto se permite presentar el siguiente informe de recepción de ofertas al proceso Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015. No. {proceso.get('numero_proceso', '')}, cuyo objeto es Contrato de {proceso.get('tipo_contrato', 'Suministro')}.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">EVALUACIÓN DE PROPUESTAS</div>
            <p>De acuerdo con el acta de cierre, se presentaron en las instalaciones de la Institución Educativa, las siguientes propuestas para ser tenidas en cuenta en el proceso contractual vigente en la Institución Educativa:</p>
            {evaluacion_html}
            {cumplimiento_html}
        </div>

        <div class="seccion">
            <p>Por lo expuesto anteriormente, el Comité evaluador determina que el proponente <strong>{ganador_nombre}</strong> con identificación número {ganador_id}, cumple con los requerimientos jurídicos, financieros, organizacionales y de experiencia solicitados en el pliego de condiciones, obteniendo 100 puntos en los criterios ponderables; por lo que le recomienda al ordenador del gasto adjudicarle el presente proceso siempre y cuando su propuesta económica no exceda el presupuesto oficial de {formato_moneda(proceso.get('valor_presupuestado', 0))} y cuya oferta fue recibida por valor de {formato_moneda(ganador_valor)} ({numero_a_letras(ganador_valor)}).</p>
        </div>

        <div class="seccion">
            <p>Dado en {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_cierre', ''))}.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto')}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 11: ACTA RECEPCIÓN DE OBSERVACIONES ====================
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
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE RECEPCIÓN DE OBSERVACIONES AL PROCESO', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <p>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015.</p>
        </div>

        <div class="seccion">
            <p>En mi calidad de ordenador del gasto de la {entidad.get('nombre', '')}, identificada con {entidad.get('nit', '')}, certifico que para el proceso de oferta pública que se detalla al inicio del presente oficio, se apertura el proceso de presentación de objeciones de que impidan continuar con el proceso de selección o que requieran correcciones o adendas en alguno de los pasos.</p>
        </div>

        <div class="seccion">
            <p><strong>Fecha:</strong> {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_cierre', ''))}</p>
        </div>

        <div class="espaciado">
            <p>Cordialmente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto')}
        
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
        <title>Respuesta Observaciones - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'RESPUESTA A LAS OBSERVACIONES DEL INFORME DE EVALUACIÓN', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <p>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">Certificación de Respuesta a Observaciones</div>
            <p>En mi calidad de ordenador del gasto de la {entidad.get('nombre', '')}, identificada con {entidad.get('nit', '')}, certifico que durante el proceso de oferta pública que se detalla al inicio del presente oficio, <strong>No se presentaron objeciones de ningún tipo</strong> que impidan continuar con el proceso de selección o que requieran correcciones o adendas en alguno de los pasos.</p>
        </div>

        <div class="seccion">
            <p><strong>Lugar y Fecha:</strong> {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_adjudicacion', proceso.get('fecha_cierre', '')))}</p>
        </div>

        <div class="espaciado">
            <p>Cordialmente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Ordenador del Gasto')}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 13: RESOLUCIÓN DE ADJUDICACIÓN ====================
def plantilla_resolucion_adjudicacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    proveedor_id = proveedor.get('identificacion', proveedor.get('cedula', ''))
    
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
        
        <div class="seccion texto-centrado">
            <p><strong>PROCESO DE SELECCIÓN PARA RÉGIMEN ESPECIAL DE CONTRATACIÓN</strong></p>
        </div>

        <div class="seccion">
            <p>El rector de La Institución Educativa, como orientador en la ejecución del proyecto educativo institucional y en uso de sus atribuciones y en especial las conferidas por la ley 715 de 2001 y las conferidas en el Reglamento de Contratación aprobadas por el Consejo Directivo mediante acuerdo y acta debidamente suscritos.</p>
        </div>

        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO</div>
            <div class="considerando">
                <p>Que el artículo 11 numeral 1º y artículo 30 numeral 1º de la ley 80 de 1993, establece que será competencia del ordenador del gasto de la entidad, ordenar y dirigir la celebración de licitaciones o concursos públicos y para la escogencia del contratista.</p>
                <p>Que en el art.13 de la ley 715 de 2001 se establece que los actos y contratos de cuantía superior a veinte (20) salarios mínimos mensuales se regirán por las reglas de la contratación estatal, teniendo en cuenta su valor y naturaleza, y las circunstancias en las que se celebren.</p>
                <p>Que Ninguna otra norma de la Ley 80 de 1993 será aplicable a los actos y contratos de cuantía inferior a veinte (20) salarios mínimos mensuales que hayan de vincularse a las cuentas de los Fondos, según lo establece el art.13 de la ley 715 de 2001 en su último párrafo.</p>
                <p>Que para tal efecto se publicó en las carteleras de la Institución los documentos que respaldan la siguiente convocatoria pública de selección abreviada por mínima cuantía.</p>
                <p>Que conforme a lo previsto en la ley 80 de 1993 y decretos reglamentarios, en el presente proceso contractual existe propuesta hábil para la adjudicación y que la propuesta hecha por el proponente {proveedor_nombre}.</p>
                <p>Que el proponente antes descrito cumple con los requisitos establecidos en la invitación pública.</p>
            </div>
        </div>

        <div class="seccion texto-centrado">
            <p><strong>RESUELVE</strong></p>
        </div>

        <div class="seccion">
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO PRIMERO:</span> Adjudicar La Invitación Pública por Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior a los 20 SMLMV según art.13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno de contratación de la entidad según lo establecido en el numeral 6 del art.2.3.1.6.3.5 del decreto 1075 de 2015 al proveedor que mayor calificación obtuvo durante el proceso de evaluación de propuesta, determinado en el cronograma de actividades para la evaluación de propuestas.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO SEGUNDO:</span> Que al proponente <strong>{proveedor_nombre}</strong>, le fue elegido y se le Adjudicó La Invitación Pública por selección abreviada de mínima cuantía, dado que obtuvo el mayor puntaje de calificación.</p>
            </div>
            
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO TERCERO:</span> Las obligaciones derivadas del presente contrato, se cancelarán con cargo a los recursos de los Fondos de Servicios Educativos, respaldados con la disponibilidad y compromiso correspondiente que garantizan el debido proceso en el ciclo presupuestal como prerrequisito de ciclo de contratación estatal.</p>
            </div>
        </div>

        <div class="seccion texto-centrado">
            <p><strong>COMUNÍQUESE Y CÚMPLASE.</strong></p>
            <p>Dado en el Municipio de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, el día {formato_fecha(proceso.get('fecha_adjudicacion', ''))}.</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Contratante y Rector(a) - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 14: COMUNICACIÓN ACEPTACIÓN DE OFERTA ====================
def plantilla_comunicacion_aceptacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    proveedor_id = proveedor.get('identificacion', proveedor.get('cedula', ''))
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Comunicación Aceptación - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'COMUNICACIÓN DE ACEPTACIÓN DE LA OFERTA', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_adjudicacion', ''))}</p>
        </div>

        <div class="seccion">
            <p>Señor</p>
            <p><strong>{proveedor_nombre}</strong></p>
            <p>{proveedor_id}</p>
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}</p>
        </div>

        <div class="seccion">
            <p><strong>Asunto:</strong> Comunicación de aceptación de la oferta presentada</p>
        </div>

        <div class="seccion">
            <p>Cordial saludo,</p>
            <p>Por medio de la presente, nos permitimos informarle que su oferta para el proceso de contratación para la adquisición de: <strong>{proceso.get('objeto_contrato', '')}</strong>, fue aceptada de manera expresa e incondicional por la Institución Educativa, de acuerdo con lo establecido en el decreto 1510 de 2013.</p>
            <p>El presente documento de aceptación de la oferta y la propuesta presentada por su empresa, constituyen para todos los efectos parte integral de los documentos legales y reglamentarios de la invitación pública del día {formato_fecha(proceso.get('fecha_apertura', ''))}, con base en el cual se hará el registro presupuestal conforme al artículo 4 del decreto 2516 de 2011 y al artículo 85 del decreto 1510 de 2013.</p>
        </div>

        <div class="espaciado">
            <p>Cordialmente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Contratante y Rector(a) - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 15: CONTRATO ====================
def plantilla_contrato(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    proveedor_id = proveedor.get('identificacion', proveedor.get('cedula', ''))
    representante_nombre = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', ''))
    representante_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', ''))
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Contrato - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'CONTRATO DE ' + proceso.get('tipo_contrato', 'SUMINISTRO').upper(), entidad.get('logo_entidad'))}
        
        {generar_caratula_contrato(proceso, entidad, proveedor)}

        <div class="seccion">
            <p>Entre los suscritos a saber, <strong>{entidad.get('rector_nombre', '')}</strong>, mayor de edad, identificado con cédula de ciudadanía número {entidad.get('rector_cedula', '')}, en su condición de Rector de la {entidad.get('nombre', '')}, facultado para contratar de conformidad con el Decreto 1075 de 2015, la Ley 80 de 1993, Ley 1150 de 2007, Decreto 1510 de 2013 compilado en el decreto 1082 de 2015, y demás disposiciones legales a la celebración del mismo y las que se expidan durante su vigencia; quien en adelante y para los efectos del presente contrato se denominará el contratante {entidad.get('nombre', '')} con el funcionario {entidad.get('rector_nombre', '')} identificado con {entidad.get('rector_cedula', '')} como Ordenador del Gasto de la entidad y de la otra <strong>{representante_nombre}</strong>, identificado con {representante_cedula}, en representación legal de {proveedor_nombre} con {proveedor_id}, Quien para los efectos jurídicos del presente acto se denominará EL CONTRATISTA, hemos acordado celebrar el presente contrato, que se regirá por las normas vigentes en materia contractual y las siguientes cláusulas, previas las siguientes consideraciones:</p>
        </div>

        <div class="seccion">
            <div class="considerando">
                <p>Que la Ley 715 de 2001, en su artículo 10, Funciones de Rectores o Directores. Numeral 10.16 dispone que: "Administrar el Fondo de Servicios Educativos y los recursos que por incentivos se le asignen, en los términos de la presente ley."</p>
                <p>El Decreto 1075 de 2015 en su artículo 2.3.1.6.3.3 señala "ADMINISTRACIÓN DEL FONDO DE SERVICIOS EDUCATIVOS. El rector o director rural en coordinación con el consejo directivo del establecimiento educativo estatal administra el Fondo de Servicios Educativos de acuerdo con las funciones otorgadas por la Ley 715 de 2001 y el presente decreto.</p>
                <p>Que igualmente el Decreto 1075 de 2015 establece claramente que el rector o director rural es el ordenador del gasto cuando en su artículo 2.3.1.6.3.4 dispone "ORDENACIÓN DEL GASTO. Los fondos de servicios educativos carecen de personería jurídica. El rector o director rural es el ordenador del gasto del Fondo de Servicios Educativos y su ejercicio no implica representación legal.</p>
                <p>Que por lo antes enunciado se autoriza la contratación con el citado contratista, toda vez que cumple con los requisitos exigidos en las disposiciones antes enunciadas, y que se verificó y se constató las exigencias señaladas por la Institución Educativa, por lo tanto, acordamos:</p>
            </div>
        </div>

        <div class="seccion">
            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA PRIMERA. OBJETO:</p>
                <p>En desarrollo del objeto contractual EL CONTRATISTA se obliga al {proceso.get('objeto_contrato', '')}, con las especificaciones técnicas y detalle de labores a realizar, según anexo 1 del presente contrato.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA SEGUNDA. OBLIGACIONES DE LAS PARTES:</p>
                <p><strong>DEL CONTRATISTA:</strong> SE OBLIGA A LA EJECUCIÓN DEL PRESENTE CONTRATO SEGÚN LAS SIGUIENTES ESPECIFICACIONES PARA CON LA {entidad.get('nombre', '')} en el momento que sea requerido y según las características contempladas en el estudio de conveniencia y oportunidad y la propuesta, los cuales hacen parte integral de este contrato;</p>
                <ol class="lista lista-numerada">
                    <li>Cumplir con el objeto del contrato con la diligencia, eficiencia y responsabilidad requerida;</li>
                    <li>Aportar los documentos necesarios para la legalidad del presente contrato,</li>
                    <li>Presentar al interventor designado evidencias físicas y soportes que den cuenta de todas las actividades desarrolladas con la respectiva cuenta de cobro.</li>
                </ol>
                <p><strong>DE LA INSTITUCIÓN EDUCATIVA:</strong></p>
                <ol class="lista lista-numerada">
                    <li>Pagar al CONTRATISTA el valor pactado previo el cumplimiento de los requisitos que se señalen;</li>
                    <li>Suministrar los documentos y la información requerida para el cabal cumplimiento del objeto contractual;</li>
                    <li>Ejercer la interventoría del presente contrato.</li>
                </ol>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA TERCERA. VALOR Y FORMA DE PAGO:</p>
                <p>El valor total del presente contrato se estima en la suma de {numero_a_letras(proceso.get('valor_presupuestado', 0))} ({formato_moneda(proceso.get('valor_presupuestado', 0))}), los cuales cancelará la INSTITUCIÓN EDUCATIVA al CONTRATISTA previa presentación correcta de la cuenta de cobro o Factura electrónica de venta, según sea el caso para las responsabilidades tributarias del contratista y la certificación del cumplimiento de las obligaciones que haga el interventor o de quien haga sus veces. La INSTITUCION EDUCATIVA deducirá de dicho valor los impuestos de Ley a que hubiere lugar.</p>
                <p class="paragrafo"><strong>PARÁGRAFO No.1.</strong> Es importante recalcar que las partes firmantes acuerdan, que durante la ejecución del contrato, se podrán realizar entregas parciales, las cuales deberán ser legalizadas mediante el acta de recibo a satisfacción con el detalle del bien o servicio entregado o terminado y con el detalle del grado de avance del contrato, y su correspondiente pago si es requerido por parte del proveedor, con el cumplimiento de requisitos legales establecidos en el manual de contratación.</p>
                <p class="paragrafo"><strong>PARÁGRAFO No.2.</strong> El presente contrato tiene como soporte presupuestal el respectivo CDP y RCP que se detalla en la carátula inicial con el respectivo valor comprometido al 100%, el cual solo podrá ser cancelado si el proveedor hizo la entrega formal del bien o servicio contratado al 100% y en caso de no poderse ejecutar el contrato completamente, el contratante se compromete a pagar al contratista únicamente el valor del grado de avance detallado en la respectiva acta de recibo a satisfacción firmada por el ordenador del gasto y en las condiciones detalladas en el parágrafo anterior.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA CUARTA. PLAZO:</p>
                <p>El plazo de la ejecución de este contrato se estipula como se detalla a continuación en la tabla adjunta. Este plazo en caso de llegarse a celebrar el contrato se contará a partir de la legalización del mismo y suscripción del acta de inicio por el contratista y el supervisor del contrato.</p>
                <table class="tabla-info">
                    <tr><td class="label">Plazo de Ejecución del Contrato</td><td>({proceso.get('plazo_dias', 0)}) días calendario</td></tr>
                    <tr><td class="label">Fecha de Inicio del contrato</td><td>{formato_fecha(proceso.get('fecha_inicio_contrato', proceso.get('fecha_apertura', '')))}</td></tr>
                    <tr><td class="label">Fecha de Finalización del contrato</td><td>{formato_fecha(proceso.get('fecha_fin_contrato', proceso.get('fecha_cierre', '')))}</td></tr>
                </table>
                <p>No obstante, si el objeto contractual se desarrolla antes del plazo señalado, habrá lugar a certificar por parte del Rector, la terminación del contrato por cumplimiento del objeto contractual.</p>
                <p class="paragrafo"><strong>PARÁGRAFO:</strong> El término de ejecución puede ser prorrogado de común acuerdo entre las partes, en los términos de la ley, siempre que se presente justificación debidamente acreditada por el interventor del contrato y en todo caso deberá realizarse la prórroga, antes de emitirse y firmarse las actas de liquidación, terminación y recibo a satisfacción.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA QUINTA. SUSPENSIÓN:</p>
                <p>En caso de presentarse suspensión en el plazo aquí previsto, se deberá elaborar la respectiva acta, la cual contendrá la causal de suspensión y deberá ser firmada por el Interventor designado y EL CONTRATISTA; una vez terminados los eventos que dieron origen a la suspensión, se suscribirá un acta en la que se dejará constancia de la reanudación de actividades.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA SEXTA. INDEMNIDAD:</p>
                <p>En cumplimiento al artículo 6º del Decreto 4828 de 2008, el contratista se obliga a mantener indemne a la Institución Educativa por todo reclamo, demanda, acción legal y costos que puedan causarse o surgir por daños o lesiones a personas o bienes ocasionados por el Contratista o el personal que éste contrate, durante la ejecución del objeto contractual.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA SÉPTIMA. CLÁUSULA PENAL PECUNIARIA:</p>
                <p>En caso de declaratoria de caducidad o de incumplimiento de las obligaciones que contrajo EL CONTRATISTA, podrá LA INSTITUCIÓN EDUCATIVA imponer una sanción pecuniaria la cual tendrá un monto del cien por ciento (100 %) del valor del contrato sin perjuicio de adelantar las acciones legales y administrativas pertinentes en caso de que las cuantías de los perjuicios ocasionados a la INSTITUCIÓN EDUCATIVA, superen el valor de la cláusula penal.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA OCTAVA. INTERVENTORÍA:</p>
                <p>La interventoría de este contrato será ejercida por la persona que designe el ordenador del gasto de la institución educativa, mediante escrito adjunto al presente contrato en el anexo 2.</p>
                <p class="paragrafo"><strong>PARÁGRAFO.</strong> El Interventor designado velará por el cumplimiento de las obligaciones contractuales pactadas y de las establecidas en el ordenamiento jurídico vigente.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA NOVENA. CESIÓN Y SUBCONTRATACIÓN:</p>
                <p>EL CONTRATISTA no podrá ceder total ni parcialmente con otra persona natural o jurídica el presente contrato, sin el consentimiento previo y escrito de la INSTITUCIÓN EDUCATIVA.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA DÉCIMA. VÍNCULO LEGAL:</p>
                <p>LA INSTITUCIÓN EDUCATIVA no adquiere ningún vínculo o relación de carácter laboral o similar con EL CONTRATISTA, por lo tanto, ésta tendrá derecho al valor pactado en la Cláusula Tercera de este contrato y en ningún caso se pagará al CONTRATISTA suma alguna por otro concepto. EL CONTRATISTA prestará sus servicios de manera independiente y no tendrá con LA INSTITUCIÓN EDUCATIVA relación de subordinación alguna.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA DÉCIMA PRIMERA. CAUSALES DE TERMINACIÓN DEL PRESENTE CONTRATO:</p>
                <p>El presente contrato termina por las siguientes causales: a) La ejecución total del objeto del contrato; b) El cumplimiento del plazo estipulado; c) Por acuerdo mutuo entre las partes.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA DÉCIMA SEGUNDA. VIGENCIA:</p>
                <p>La vigencia del presente contrato será por el plazo pactado en la Cláusula Cuarta.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA DÉCIMA TERCERA. PERFECCIONAMIENTO:</p>
                <p>El presente contrato quedará perfeccionado con la firma de las partes, con lo cual se entiende que hay acuerdo sobre el objeto y la contraprestación.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA DÉCIMA CUARTA. ENDOSO:</p>
                <p>Para efectos del cumplimiento de los plazos de pago, las partes acuerdan que en ningún caso las cuentas de cobro o facturas electrónicas de venta que se generen a razón del recibo a satisfacción y la respectiva acta de terminación de contrato, en ningún caso serán objeto de negociación por medio de Factoring o cualquier tipo de negociación de que implique la transferencia del título valor a nombre de un tercero diferente al contratista que firma el presente contrato.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA DÉCIMA QUINTA. AUTORIZACIÓN DE RECOLECCIÓN Y TRATAMIENTO DE DATOS:</p>
                <p>En cumplimiento de la Ley 1581 de 2012 y el Decreto 1377 de 2013 EL CONTRATISTA manifiesta que ha sido notificado de la política de privacidad de la {entidad.get('nombre', '')} y los fines con los cuales se solicitan sus datos personales, que serán empleados para la ejecución del contrato y que autoriza el uso y verificación de los mismos.</p>
                <p class="paragrafo"><strong>PARÁGRAFO.</strong> EL CONTRATISTA manifiesta que la información que ha suministrado es cierta, que no ha sido omitida ni alterada y es consciente de que la falsedad u omisión en la misma puede generarle consecuencias civiles y penales, así mismo, manifiesta que ha sido informado de sus derechos de conocer, acceder, actualizar, rectificar y suprimir los datos suministrados en las bases de datos de la {entidad.get('nombre', '')}.</p>
            </div>

            <div class="clausula">
                <p class="clausula-titulo">CLÁUSULA DÉCIMA SEXTA. DOMICILIO:</p>
                <p>Para todos los efectos legales derivados del presente contrato, se fija como domicilio contractual el Municipio de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}.</p>
            </div>
        </div>

        {generar_firmas_dobles(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), representante_nombre, representante_cedula, entidad.get('nombre', ''), proveedor_nombre, proveedor_id)}

        <div class="seccion texto-centrado">
            <p>De conformidad con lo que antecede, en ejercicio de las facultades de que son titulares cada uno de los firmantes, suscriben este Contrato en la ciudad de {entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, el día {formato_fecha(proceso.get('fecha_inicio_contrato', ''))}.</p>
        </div>
        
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
        
        {generar_caratula_contrato(proceso, entidad, proveedor)}

        <div class="seccion">
            <div class="seccion-titulo">CLÁUSULA PRIMERA. OBJETO:</div>
            <p>En desarrollo del objeto contractual EL CONTRATISTA se obliga al {proceso.get('objeto_contrato', '')}, con las especificaciones técnicas y detalle de labores a realizar:</p>
            <p>Las especificaciones técnicas se encuentran detalladas en las especificaciones de calidad del fabricante, conforme con las normas para cada producto garantizando su calidad e inocuidad y en general teniendo especial atención a los datos y especificaciones detalladas a continuación.</p>
        </div>

        <div class="seccion">
            {generar_tabla_items(items)}
        </div>

        <div class="espaciado">
            <p>Cordialmente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Contratante y Rector(a) - ' + entidad.get('nombre', ''))}
        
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
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ANEXO 2 - INTERVENTORÍA', entidad.get('logo_entidad'))}
        
        {generar_caratula_contrato(proceso, entidad, proveedor)}

        <div class="seccion">
            <p>Según Lo establecido en la <strong>CLÁUSULA OCTAVA. INTERVENTORÍA:</strong> La interventoría de este contrato será ejercida por la persona que designe el ordenador del gasto de la institución educativa, mediante escrito adjunto al presente contrato en el anexo 2, que para el presente contrato será ejercida directamente por el Rector <strong>{interventor_nombre}</strong> identificado con C.C. {interventor_cedula}.</p>
        </div>

        <div class="espaciado">
            <p>Cordialmente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Contratante y Rector(a) - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 18: ACTA DE INICIO ====================
def plantilla_acta_inicio(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    proveedor_id = proveedor.get('identificacion', proveedor.get('cedula', ''))
    representante_nombre = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', ''))
    representante_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', ''))
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta de Inicio - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE INICIO', entidad.get('logo_entidad'))}
        
        {generar_caratula_contrato(proceso, entidad, proveedor)}

        <div class="seccion">
            <p><strong>Fecha de inicio contrato:</strong> {formato_fecha(proceso.get('fecha_inicio_contrato', ''))}</p>
        </div>

        <div class="seccion">
            <p>El ordenador del gasto <strong>{entidad.get('rector_nombre', '')}</strong> de la {entidad.get('nombre', '')} y el contratista <strong>{representante_nombre}</strong>, dejamos constancia del inicio de las labores propias establecidas en el {proceso.get('objeto_contrato', '').upper()}, CONTRATO No. {proceso.get('numero_proceso', '')} y en constancia dejamos firma de la presente ACTA DE INICIO.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_dobles(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), representante_nombre, representante_cedula, entidad.get('nombre', ''), proveedor_nombre, proveedor_id)}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 19: ACTA DE FINALIZACIÓN ====================
def plantilla_acta_finalizacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    proveedor_id = proveedor.get('identificacion', proveedor.get('cedula', ''))
    representante_nombre = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', ''))
    representante_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', ''))
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta de Finalización - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE FINALIZACIÓN DE CONTRATO', entidad.get('logo_entidad'))}
        
        {generar_caratula_contrato(proceso, entidad, proveedor)}

        <div class="seccion">
            <p><strong>Fecha de finalización contrato:</strong> {formato_fecha(proceso.get('fecha_fin_contrato', ''))}</p>
        </div>

        <div class="seccion">
            <p>El ordenador del gasto <strong>{entidad.get('rector_nombre', '')}</strong> de la {entidad.get('nombre', '')} y el contratista <strong>{representante_nombre}</strong>, dejamos constancia de la finalización de las labores propias establecidas en el {proceso.get('objeto_contrato', '').upper()}, CONTRATO No. {proceso.get('numero_proceso', '')} y en constancia dejamos firma de la presente ACTA DE FINALIZACION DE CONTRATO.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_dobles(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), representante_nombre, representante_cedula, entidad.get('nombre', ''), proveedor_nombre, proveedor_id)}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 20: RECIBIDO A SATISFACCIÓN ====================
def plantilla_recibo_satisfaccion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Recibido a Satisfacción - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'RECIBIDO A SATISFACCIÓN', entidad.get('logo_entidad'))}
        
        {generar_caratula_contrato(proceso, entidad, proveedor)}

        <div class="seccion">
            <p><strong>Fecha de recibido a satisfacción:</strong> {formato_fecha(proceso.get('fecha_fin_contrato', ''))}</p>
        </div>

        <div class="seccion">
            <p>El ordenador del gasto <strong>{entidad.get('rector_nombre', '')}</strong> de la {entidad.get('nombre', '')}, en concordancia con el contrato de servicios detallado en la tabla descriptiva, dejo constancia que se recibió a satisfacción lo establecido en el objeto del contrato con las actividades propias establecidas en el {proceso.get('objeto_contrato', '').upper()}, CONTRATO No. {proceso.get('numero_proceso', '')} y en constancia de ello suscribe de la presente acta de RECIBO A SATISFACCION, para proceder al respectivo pago y cancelación del valor adeudado.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_rector(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), 'Contratante y Rector(a) - ' + entidad.get('nombre', ''))}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 21: ACTA DE LIQUIDACIÓN ====================
def plantilla_acta_liquidacion(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    proveedor_id = proveedor.get('identificacion', proveedor.get('cedula', ''))
    representante_nombre = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', ''))
    representante_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', ''))
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Acta de Liquidación - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), 'ACTA DE LIQUIDACIÓN', entidad.get('logo_entidad'))}
        
        {generar_caratula_contrato(proceso, entidad, proveedor)}

        <div class="seccion">
            <p><strong>Fecha de liquidación:</strong> {formato_fecha(proceso.get('fecha_fin_contrato', ''))}</p>
        </div>

        <div class="seccion">
            <p>El ordenador del gasto <strong>{entidad.get('rector_nombre', '')}</strong> de la {entidad.get('nombre', '')}, en concordancia con el contrato de servicios detallado en la tabla descriptiva, dejo constancia que se recibió a satisfacción lo establecido en el objeto del contrato con las actividades propias establecidas en el {proceso.get('objeto_contrato', '').upper()}, CONTRATO No. {proceso.get('numero_proceso', '')} y en constancia de ello suscribo de la presente ACTA DE LIQUIDACION, para proceder al respectivo pago y cancelación del valor adeudado.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        {generar_firmas_dobles(entidad.get('rector_nombre', ''), entidad.get('rector_cedula', ''), representante_nombre, representante_cedula, entidad.get('nombre', ''), proveedor_nombre, proveedor_id)}
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 22: CERTIFICACIÓN DE EXPERIENCIA ====================
def plantilla_certificacion_experiencia(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    proveedor_id = proveedor.get('identificacion', proveedor.get('cedula', ''))
    representante_nombre = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', ''))
    representante_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', ''))
    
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
        
        <div class="seccion">
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_cierre', ''))}</p>
        </div>

        <div class="seccion">
            <p>Rector {entidad.get('rector_nombre', '')}</p>
            <p>{entidad.get('nombre', '')}</p>
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}</p>
        </div>

        <div class="seccion">
            <p><strong>Asunto:</strong> Certificación de experiencia en contratación pública</p>
        </div>

        <div class="seccion">
            <p>Yo, <strong>{representante_nombre}</strong> identificado con C.C. {representante_cedula} en propietario y/o Representación legal de la empresa {proveedor_nombre}, certifico bajo la gravedad de juramento que tengo experiencia amplia y suficiente en la ejecución de contratos públicos con entidades gubernamentales de orden municipal y departamental, los cuales fueron exitosamente terminados con el cumplimiento al 100% de las obligaciones que en ellos se pactaron. Es de anotar que la presente certificación se emite en cumplimiento de lo establecido en el reglamento interno de contratación de la entidad que hace la solicitud para las compras y adquisiciones según lo establecido en el art.13 de la ley 715 de 2001. Con lo cual se cumple uno de los requisitos exigidos para realizar la calificación de los oferentes en los procesos de selección interna de proveedores, tal como lo especifica el manual de contratación de la entidad.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        <div class="firma-unica">
            <div class="firma-linea">
                <div class="firma-nombre">{representante_nombre}</div>
                <div class="firma-cargo">C.C. {representante_cedula}</div>
                <div class="firma-cargo">{proveedor_nombre}</div>
            </div>
        </div>
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 23: DECLARACIÓN NO INHABILIDADES ====================
def plantilla_declaracion_inhabilidades(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    representante_nombre = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', ''))
    representante_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', ''))
    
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
        
        <div class="seccion">
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_cierre', ''))}</p>
        </div>

        <div class="seccion">
            <p>Rector {entidad.get('rector_nombre', '')}</p>
            <p>{entidad.get('nombre', '')}</p>
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}</p>
        </div>

        <div class="seccion">
            <p><strong>Referencia:</strong> Certificación de inhabilidades e incompatibilidades.</p>
            <p><strong>Asunto:</strong> Declaración De No Estar Incurso En Inhabilidades Ni Incompatibilidades</p>
        </div>

        <div class="seccion">
            <p>Cordial saludo,</p>
            <p><strong>{representante_nombre}</strong>, identificado con la C.C. {representante_cedula} obrando en calidad y a Nombre Propio, Declaro bajo la Gravedad de Juramento que ni yo en Nombre Propio, ni la Empresa y/o negocio que represento, nos encontramos incurso en ninguna de las causas de inhabilidad, incompatibilidad y prohibiciones establecidas en la Constitución Política, normas generales, especialmente las contenidas en los artículos 8 y 9 de la Ley 80 de 1993, para contratar con el estado. Así como las sanciones y causales de nulidad establecidas por transgresión a las mismas en los artículos 26 numeral 7, art.44 y art.52 del Estatuto Contractual ley 80 de 1993.</p>
            <p>Declaro bajo la gravedad del juramento que ENTIENDO a cabalidad los riesgos que conlleva la firma del presente documento, que no me encuentro incurso en ninguna de ellas, ni mis socios, ni tampoco la sociedad y/o establecimientos de comercio que represento y que están a mi nombre.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        <div class="firma-unica">
            <div class="firma-linea">
                <div class="firma-nombre">{representante_nombre}</div>
                <div class="firma-cargo">C.C. {representante_cedula}</div>
                <div class="firma-cargo">{proveedor_nombre}</div>
            </div>
        </div>
        
    </body>
    </html>
    '''

# ==================== PLANTILLA 24: ACEPTACIÓN DEL CONTRATO ====================
def plantilla_aceptacion_contrato(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    proveedor_nombre = proveedor.get('razon_social', proveedor.get('nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', '')))
    representante_nombre = proveedor.get('representante_legal_nombre', proveedor.get('nombres', '') + ' ' + proveedor.get('apellidos', ''))
    representante_cedula = proveedor.get('representante_legal_cedula', proveedor.get('cedula', ''))
    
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
        
        <div class="seccion">
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}, {formato_fecha(proceso.get('fecha_cierre', ''))}</p>
        </div>

        <div class="seccion">
            <p>Rector {entidad.get('rector_nombre', '')}</p>
            <p>{entidad.get('nombre', '')}</p>
            <p>{entidad.get('municipio', '')}, {entidad.get('departamento', 'Antioquia')}</p>
        </div>

        <div class="seccion">
            <p><strong>Asunto:</strong> Aceptación del {proceso.get('objeto_contrato', '').upper()}</p>
        </div>

        <div class="seccion">
            <p>Respetuoso saludo:</p>
            <p>En atención a su oficio Comunicación de aceptación de oferta de fecha {formato_fecha(proceso.get('fecha_adjudicacion', ''))}, me permito comunicarle que estoy en capacidad de aceptar la contratación seleccionada para la cual hice presentación de oferta y así mismo cumplir con la exigencia contractual, para el objeto: "{proceso.get('objeto_contrato', '')}".</p>
            <p>Manifiesto bajo la gravedad de juramento que no existe ningún tipo de inhabilidad o incompatibilidad de las previstas en la Ley, que impidan presentar propuesta y/o celebrar contratos con esta institución. Igualmente declaro que en caso de sobrevenir alguna inhabilidad, me haré responsable frente a la {entidad.get('nombre', '')} y ante terceros, por los perjuicios que se llegaren a ocasionar.</p>
            <p>Señalo como dirección para efectos de esta Contratación es la que se encuentra registrada en el Rut que fue aportado al momento de la postulación del proceso.</p>
        </div>

        <div class="espaciado">
            <p>Atentamente,</p>
        </div>

        <div class="firma-unica">
            <div class="firma-linea">
                <div class="firma-nombre">{representante_nombre}</div>
                <div class="firma-cargo">C.C. {representante_cedula}</div>
                <div class="firma-cargo">{proveedor_nombre}</div>
            </div>
        </div>
        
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
    7: plantilla_acta_recepcion,
    8: plantilla_acta_cierre,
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
    20: plantilla_recibo_satisfaccion,
    21: plantilla_acta_liquidacion,
    22: plantilla_certificacion_experiencia,
    23: plantilla_declaracion_inhabilidades,
    24: plantilla_aceptacion_contrato,
}

def generar_html_formato(formato_id: int, proceso: Dict, entidad: Dict, proveedor: Dict = None, items: List[Dict] = None) -> str:
    """Genera el HTML completo para un formato específico"""
    plantilla = PLANTILLAS.get(formato_id)
    if not plantilla:
        raise ValueError(f"Formato {formato_id} no encontrado")
    
    return plantilla(proceso, entidad, proveedor or {}, items or [])
