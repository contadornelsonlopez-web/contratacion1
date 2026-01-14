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

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: 'Times New Roman', Times, serif;
    font-size: 12pt;
    line-height: 1.5;
    color: #000;
    background: #fff;
    padding: 20mm;
    max-width: 210mm;
    margin: 0 auto;
}

.encabezado {
    text-align: center;
    margin-bottom: 20px;
    border-bottom: 2px solid #000;
    padding-bottom: 15px;
}

.encabezado .logo-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
}

.encabezado .logo {
    max-height: 80px;
    max-width: 120px;
}

.encabezado h1 {
    font-size: 11pt;
    font-weight: bold;
    text-transform: uppercase;
    margin: 5px 0;
}

.encabezado h2 {
    font-size: 14pt;
    font-weight: bold;
    text-transform: uppercase;
    margin: 10px 0;
}

.encabezado .entidad-info {
    font-size: 10pt;
}

.titulo-documento {
    text-align: center;
    font-weight: bold;
    font-size: 14pt;
    text-transform: uppercase;
    margin: 20px 0;
    padding: 10px;
    background: #f0f0f0;
    border: 1px solid #000;
}

.subtitulo {
    font-weight: bold;
    font-size: 12pt;
    margin: 15px 0 10px 0;
    text-transform: uppercase;
}

.seccion {
    margin: 15px 0;
}

.seccion-titulo {
    font-weight: bold;
    text-transform: uppercase;
    margin-bottom: 10px;
    font-size: 11pt;
}

p, .parrafo {
    text-align: justify;
    margin: 10px 0;
    text-indent: 0;
}

.tabla {
    width: 100%;
    border-collapse: collapse;
    margin: 15px 0;
    font-size: 10pt;
}

.tabla th, .tabla td {
    border: 1px solid #000;
    padding: 8px;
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
    margin: 15px 0;
}

.tabla-info td {
    padding: 5px 10px;
    vertical-align: top;
}

.tabla-info .label {
    font-weight: bold;
    width: 35%;
}

.lista {
    margin: 10px 0 10px 30px;
}

.lista li {
    margin: 5px 0;
    text-align: justify;
}

.lista-numerada {
    list-style-type: decimal;
}

.lista-viñetas {
    list-style-type: disc;
}

.firmas {
    margin-top: 50px;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
}

.firma {
    width: 45%;
    text-align: center;
    margin-top: 30px;
}

.firma-unica {
    width: 100%;
    text-align: center;
    margin-top: 40px;
}

.firma .linea {
    border-top: 1px solid #000;
    width: 250px;
    margin: 50px auto 5px auto;
}

.firma .nombre {
    font-weight: bold;
    text-transform: uppercase;
}

.firma .cedula {
    font-size: 10pt;
}

.firma .cargo {
    font-size: 10pt;
}

.firma .entidad {
    font-size: 10pt;
}

.firma-imagen {
    max-height: 60px;
    margin-bottom: 5px;
}

.considerando {
    margin: 15px 0;
}

.considerando p {
    margin: 10px 0;
    text-indent: 20px;
}

.articulo {
    margin: 15px 0;
}

.articulo-titulo {
    font-weight: bold;
    text-transform: uppercase;
}

.clausula {
    margin: 20px 0;
}

.clausula-titulo {
    font-weight: bold;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.lugar-fecha {
    text-align: right;
    margin: 20px 0;
    font-style: italic;
}

.nota {
    font-size: 10pt;
    font-style: italic;
    margin: 10px 0;
    padding: 10px;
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
</style>
'''

def generar_encabezado(entidad: Dict, numero_proceso: str, titulo_formato: str, logo_entidad: str = None) -> str:
    logo_html = f'<img src="{logo_entidad}" class="logo" alt="Logo">' if logo_entidad else ''
    
    return f'''
    <div class="encabezado">
        <div class="logo-container">
            <div>{logo_html}</div>
            <div>
                <h1>{entidad.get('nombre', '')}</h1>
                <div class="entidad-info">NIT: {entidad.get('nit', '')}</div>
                <div class="entidad-info">{entidad.get('municipio', '')}</div>
            </div>
            <div>{logo_html}</div>
        </div>
    </div>
    <div class="titulo-documento">{titulo_formato}<br>No. {numero_proceso}</div>
    '''

def generar_firmas_dobles(rector: Dict, contratista: Dict, entidad: Dict, firma_rector: str = None) -> str:
    firma_img = f'<img src="{firma_rector}" class="firma-imagen" alt="Firma">' if firma_rector else ''
    
    return f'''
    <div class="firmas">
        <div class="firma">
            <div class="linea"></div>
            {firma_img}
            <div class="nombre">{rector.get('nombre', '')}</div>
            <div class="cedula">C.C. {rector.get('cedula', '')}</div>
            <div class="cargo">Ordenador del Gasto</div>
            <div class="entidad">{entidad.get('nombre', '')}</div>
            <div class="entidad">{entidad.get('nit', '')}</div>
        </div>
        <div class="firma">
            <div class="linea"></div>
            <div class="nombre">{contratista.get('representante_legal_nombre', contratista.get('nombres', '')) + ' ' + contratista.get('apellidos', '')}</div>
            <div class="cedula">C.C. {contratista.get('representante_legal_cedula', contratista.get('cedula', ''))}</div>
            <div class="cargo">Contratista</div>
            <div class="entidad">{contratista.get('razon_social', '')}</div>
            <div class="entidad">{contratista.get('identificacion', contratista.get('cedula', ''))}</div>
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

# Plantilla completa para cada formato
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
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), '1. ESTUDIOS PREVIOS', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <div class="seccion-titulo">1.1 DEFINICIÓN DE LA NECESIDAD</div>
            <p>La {entidad.get('nombre', '')}, identificada con NIT {entidad.get('nit', '')}, requiere contratar 
            <strong>{proceso.get('objeto_contrato', '')}</strong>, para garantizar la adecuada prestación del servicio 
            educativo, de conformidad con lo establecido en la Ley 715 de 2001 y el Decreto 4791 de 2008.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">1.2 RESUMEN DEL CONTRATO</div>
            <table class="tabla">
                <tr><th>Concepto</th><th>Detalle</th></tr>
                <tr><td>Entidad</td><td>{entidad.get('nombre', '')}</td></tr>
                <tr><td>NIT</td><td>{entidad.get('nit', '')}</td></tr>
                <tr><td>Objeto del Contrato</td><td>{proceso.get('objeto_contrato', '')}</td></tr>
                <tr><td>Tipo de Contrato</td><td>{proceso.get('tipo_contrato', 'Suministro')}</td></tr>
                <tr><td>Valor Presupuestado</td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))})</td></tr>
                <tr><td>Plazo de Ejecución</td><td>{proceso.get('plazo_dias', 0)} días calendario</td></tr>
                <tr><td>CDP No.</td><td>{proceso.get('cdp_numero', '')}</td></tr>
                <tr><td>Rubro Presupuestal</td><td>{proceso.get('rubro_presupuestal', '')}</td></tr>
                <tr><td>Fuente de Recursos</td><td>{proceso.get('fuente_recursos', '')}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">2. ESPECIFICACIONES TÉCNICAS</div>
            {generar_tabla_items(items)}
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">3. FUNDAMENTOS JURÍDICOS</div>
            <p>El presente proceso de contratación se fundamenta en:</p>
            <ul class="lista lista-viñetas">
                <li>Ley 715 de 2001 - Sistema General de Participaciones</li>
                <li>Decreto 4791 de 2008 - Fondos de Servicios Educativos</li>
                <li>Decreto 1075 de 2015 - Reglamentación del Sector Educación</li>
                <li>Reglamento Interno de Contratación de la Entidad</li>
            </ul>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">4. REQUISITOS HABILITANTES</div>
            <p>Los proponentes deberán presentar los siguientes documentos:</p>
            <ul class="lista lista-numerada">
                <li>Propuesta económica debidamente firmada</li>
                <li>Fotocopia del documento de identidad</li>
                <li>RUT actualizado</li>
                <li>Certificado de antecedentes fiscales (Contraloría)</li>
                <li>Certificado de antecedentes disciplinarios (Procuraduría)</li>
                <li>Certificado de antecedentes judiciales (Policía)</li>
                <li>Certificación bancaria</li>
            </ul>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">5. CRITERIOS DE EVALUACIÓN</div>
            <table class="tabla">
                <tr><th>Criterio</th><th>Porcentaje</th></tr>
                <tr><td>Precio de la propuesta más favorable</td><td>50%</td></tr>
                <tr><td>Cumplimiento en documentación legal</td><td>40%</td></tr>
                <tr><td>Garantía y respaldo por escrito</td><td>10%</td></tr>
                <tr class="total-fila"><td>TOTAL</td><td>100%</td></tr>
            </table>
        </div>
        
        <div class="lugar-fecha">
            Dado en {entidad.get('municipio', '')}, {formato_fecha(proceso.get('created_at', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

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
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), '2. RESOLUCIÓN DE APERTURA', entidad.get('logo_entidad'))}
        
        <p class="centrado resaltado mayusculas">
            "Por medio del cual se ordena la apertura del proceso de oferta pública, cuyo objeto consiste en: 
            {proceso.get('objeto_contrato', '')}"
        </p>
        
        <p class="centrado">
            <strong>{entidad.get('rector_nombre', '').upper()}</strong><br>
            mayor de edad, residente en {entidad.get('municipio', '')}<br>
            en calidad de Ordenador del Gasto de la {entidad.get('nombre', '')}
        </p>
        
        <p>en ejercicio de las atribuciones conferidas en la Constitución Nacional, la Ley 80 de 1993, 
        la Ley 1150 de 2007, el Decreto 1082 de 2015, en desarrollo de las funciones administrativas y legales 
        establecidas en el artículo 2.3.1.6.3.6 del Decreto 1075 de 2015 y en la Ley 715 de 2001.</p>
        
        <div class="seccion">
            <div class="seccion-titulo">CONSIDERANDO</div>
            <div class="considerando">
                <p>Que la {entidad.get('nombre', '')} es una institución educativa oficial que maneja recursos 
                del Fondo de Servicios Educativos.</p>
                <p>Que de conformidad con la Ley 715 de 2001 y el Decreto 4791 de 2008, los Fondos de Servicios 
                Educativos son cuentas contables creadas como mecanismo de gestión presupuestal.</p>
                <p>Que existe la necesidad de contratar {proceso.get('objeto_contrato', '')}.</p>
                <p>Que el valor del presupuesto oficial del presente proceso asciende a la suma de 
                {formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))}).</p>
                <p>Que se cuenta con disponibilidad presupuestal según CDP No. {proceso.get('cdp_numero', '')}.</p>
            </div>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">RESUELVE</div>
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO PRIMERO:</span> ORDENAR la apertura del proceso de 
                contratación No. {proceso.get('numero_proceso', '')} cuyo objeto es: {proceso.get('objeto_contrato', '')}.</p>
            </div>
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO SEGUNDO:</span> El presupuesto oficial del proceso 
                asciende a la suma de {formato_moneda(proceso.get('valor_presupuestado', 0))} 
                ({numero_a_letras(proceso.get('valor_presupuestado', 0))}).</p>
            </div>
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO TERCERO:</span> El plazo de ejecución del contrato 
                será de {proceso.get('plazo_dias', 0)} días calendario.</p>
            </div>
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO CUARTO:</span> La fecha de cierre del proceso será 
                el {formato_fecha(proceso.get('fecha_cierre', ''))}.</p>
            </div>
            <div class="articulo">
                <p><span class="articulo-titulo">ARTÍCULO QUINTO:</span> La presente resolución rige a partir 
                de la fecha de su expedición.</p>
            </div>
        </div>
        
        <p class="centrado resaltado">PUBLÍQUESE Y CÚMPLASE</p>
        
        <div class="lugar-fecha">
            Dada en {entidad.get('municipio', '')}, el día {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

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
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), '3. AVISO DE CONVOCATORIA E INVITACIÓN PÚBLICA', entidad.get('logo_entidad'))}
        
        <div class="seccion">
            <div class="seccion-titulo">OBJETO</div>
            <p class="resaltado">{proceso.get('objeto_contrato', '')}</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">MODALIDAD DE SELECCIÓN</div>
            <p>Proceso de Selección para Régimen especial de contratación, para procesos con costo inferior 
            a los 20 SMLMV según Art. 13 de la Ley 715 de 2001 y con fundamentos en el reglamento interno 
            de contratación de la entidad según lo establecido en el numeral 6 del Art. 2.3.1.6.3.5 del 
            Decreto 1075 de 2015.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">PRESUPUESTO</div>
            <p>El presupuesto oficial para esta contratación corresponde a la suma de 
            <strong>{formato_moneda(proceso.get('valor_presupuestado', 0))}</strong> 
            ({numero_a_letras(proceso.get('valor_presupuestado', 0))}), respaldado con el Certificado de 
            Disponibilidad Presupuestal No. {proceso.get('cdp_numero', '')}.</p>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">DATOS DE LA ENTIDAD</div>
            <table class="tabla-info">
                <tr><td class="label">Entidad:</td><td>{entidad.get('nombre', '')}</td></tr>
                <tr><td class="label">NIT:</td><td>{entidad.get('nit', '')}</td></tr>
                <tr><td class="label">Dirección:</td><td>{entidad.get('direccion', '')}</td></tr>
                <tr><td class="label">Municipio:</td><td>{entidad.get('municipio', '')}</td></tr>
                <tr><td class="label">Teléfono:</td><td>{entidad.get('telefono', '')}</td></tr>
                <tr><td class="label">Correo:</td><td>{entidad.get('correo', '')}</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">CRONOGRAMA</div>
            <table class="tabla">
                <tr><th>Actividad</th><th>Fecha</th></tr>
                <tr><td>Publicación de la invitación</td><td>{formato_fecha(proceso.get('fecha_apertura', ''))}</td></tr>
                <tr><td>Recepción de propuestas</td><td>Hasta {formato_fecha(proceso.get('fecha_cierre', ''))}</td></tr>
                <tr><td>Plazo de ejecución</td><td>{proceso.get('plazo_dias', 0)} días calendario</td></tr>
            </table>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">ESPECIFICACIONES TÉCNICAS</div>
            {generar_tabla_items(items)}
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">CRITERIOS HABILITANTES</div>
            <ul class="lista lista-viñetas">
                <li>Capacidad técnica</li>
                <li>Capacidad legal</li>
                <li>Menor precio ofrecido</li>
            </ul>
        </div>
        
        <div class="seccion">
            <div class="seccion-titulo">CONVOCATORIA A VEEDURÍAS CIUDADANAS</div>
            <p>Para garantizar la participación ciudadana y mediante este aviso se convoca a las veedurías 
            ciudadanas que estén interesadas en participar en el proceso.</p>
        </div>
        
        <div class="lugar-fecha">
            Dado en {entidad.get('municipio', '')}, {formato_fecha(proceso.get('fecha_apertura', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

def plantilla_contrato(proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    prov_nombre = proveedor.get('razon_social', f"{proveedor.get('nombres', '')} {proveedor.get('apellidos', '')}") if proveedor else 'POR DEFINIR'
    prov_id = proveedor.get('identificacion', proveedor.get('cedula', '')) if proveedor else ''
    prov_rep = proveedor.get('representante_legal_nombre', prov_nombre) if proveedor else ''
    prov_rep_cc = proveedor.get('representante_legal_cedula', prov_id) if proveedor else ''
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Contrato - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), f"15. CONTRATO DE {proceso.get('tipo_contrato', 'SUMINISTRO').upper()}", entidad.get('logo_entidad'))}
        
        <table class="tabla">
            <tr><th colspan="2" class="centrado">INFORMACIÓN DEL CONTRATO</th></tr>
            <tr><td><strong>Número de Contrato:</strong></td><td>{proceso.get('numero_proceso', '')}</td></tr>
            <tr><td><strong>Fecha del Contrato:</strong></td><td>{formato_fecha(proceso.get('fecha_adjudicacion', ''))}</td></tr>
            <tr><td><strong>Objeto:</strong></td><td>{proceso.get('objeto_contrato', '')}</td></tr>
            <tr><td><strong>Valor:</strong></td><td>{formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))})</td></tr>
            <tr><td><strong>Plazo:</strong></td><td>{proceso.get('plazo_dias', 0)} días calendario</td></tr>
            <tr><td><strong>CDP No.:</strong></td><td>{proceso.get('cdp_numero', '')}</td></tr>
        </table>
        
        <table class="tabla">
            <tr>
                <th class="centrado">CONTRATANTE</th>
                <th class="centrado">CONTRATISTA</th>
            </tr>
            <tr>
                <td>
                    <strong>{entidad.get('nombre', '')}</strong><br>
                    NIT: {entidad.get('nit', '')}<br>
                    Rector: {entidad.get('rector_nombre', '')}<br>
                    C.C.: {entidad.get('rector_cedula', '')}
                </td>
                <td>
                    <strong>{prov_nombre}</strong><br>
                    {prov_id}<br>
                    Rep. Legal: {prov_rep}<br>
                    C.C.: {prov_rep_cc}
                </td>
            </tr>
        </table>
        
        <p>Entre los suscritos a saber, <strong>{entidad.get('rector_nombre', '').upper()}</strong>, identificado con 
        C.C. {entidad.get('rector_cedula', '')}, en calidad de Ordenador del Gasto de la {entidad.get('nombre', '')}, 
        quien para efectos del presente contrato se denominará EL CONTRATANTE, y de otra parte 
        <strong>{prov_rep.upper() if prov_rep else 'POR DEFINIR'}</strong>, identificado con C.C. {prov_rep_cc}, 
        actuando en representación de {prov_nombre}, quien se denominará EL CONTRATISTA, hemos convenido 
        celebrar el presente contrato de {proceso.get('tipo_contrato', 'suministro')}.</p>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA PRIMERA. OBJETO</div>
            <p>EL CONTRATISTA se obliga a {proceso.get('objeto_contrato', '')}, con las especificaciones 
            técnicas descritas en el Anexo 1 del presente contrato.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA SEGUNDA. VALOR Y FORMA DE PAGO</div>
            <p>El valor total del presente contrato es de {formato_moneda(proceso.get('valor_presupuestado', 0))} 
            ({numero_a_letras(proceso.get('valor_presupuestado', 0))}), pagadero mediante transferencia electrónica 
            una vez se verifique el cumplimiento a satisfacción del objeto contractual.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA TERCERA. PLAZO</div>
            <p>El plazo de ejecución del presente contrato es de {proceso.get('plazo_dias', 0)} días calendario, 
            contados a partir de la suscripción del acta de inicio.</p>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA CUARTA. OBLIGACIONES DEL CONTRATISTA</div>
            <ul class="lista lista-numerada">
                <li>Cumplir con el objeto del contrato en los términos pactados.</li>
                <li>Entregar los bienes/servicios en las condiciones de calidad requeridas.</li>
                <li>Responder por la calidad y garantía de los bienes/servicios.</li>
                <li>Cumplir con las normas de seguridad y salud en el trabajo.</li>
            </ul>
        </div>
        
        <div class="clausula">
            <div class="clausula-titulo">CLÁUSULA QUINTA. SUPERVISIÓN</div>
            <p>La supervisión del presente contrato será ejercida por {proceso.get('interventor_nombre', entidad.get('rector_nombre', ''))}.</p>
        </div>
        
        <div class="lugar-fecha">
            Suscrito en {entidad.get('municipio', '')}, el día {formato_fecha(proceso.get('fecha_adjudicacion', ''))}
        </div>
        
        {generar_firmas_dobles(
            {'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')},
            proveedor if proveedor else {},
            entidad,
            entidad.get('logo_firma_rector')
        ) if proveedor else generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

# Diccionario de plantillas
PLANTILLAS = {
    1: plantilla_estudios_previos,
    2: plantilla_resolucion_apertura,
    3: plantilla_invitacion_publica,
    15: plantilla_contrato,
}

def generar_formato_html(formato_id: int, proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    """Genera el HTML completo de un formato"""
    plantilla = PLANTILLAS.get(formato_id)
    
    if plantilla:
        return plantilla(proceso, entidad, proveedor, items)
    
    # Plantilla genérica para formatos no implementados aún
    return generar_plantilla_generica(formato_id, proceso, entidad, proveedor, items)

def generar_plantilla_generica(formato_id: int, proceso: Dict, entidad: Dict, proveedor: Dict, items: List[Dict]) -> str:
    """Genera una plantilla genérica para formatos pendientes de implementación completa"""
    from formatos import FORMATOS_LISTA, generar_formato
    
    formato_info = next((f for f in FORMATOS_LISTA if f['id'] == formato_id), None)
    titulo = formato_info['nombre'] if formato_info else f'Formato {formato_id}'
    
    # Obtener el contenido JSON del formato
    contenido = generar_formato(formato_id, proceso, entidad, proveedor, items)
    
    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>{titulo} - {proceso.get('numero_proceso', '')}</title>
        {CSS_ESTILOS}
    </head>
    <body>
        {generar_encabezado(entidad, proceso.get('numero_proceso', ''), f"{formato_id}. {titulo.upper()}", entidad.get('logo_entidad'))}
        
        <div class="seccion">
            {renderizar_contenido_json(contenido.get('contenido', {}))}
        </div>
        
        <div class="lugar-fecha">
            {entidad.get('municipio', '')}, {formato_fecha(proceso.get('created_at', ''))}
        </div>
        
        {generar_firma_unica({'nombre': entidad.get('rector_nombre', ''), 'cedula': entidad.get('rector_cedula', '')}, entidad, entidad.get('logo_firma_rector'))}
    </body>
    </html>
    '''

def renderizar_contenido_json(contenido: Dict, nivel: int = 0) -> str:
    """Renderiza contenido JSON como HTML"""
    html = ''
    
    for key, value in contenido.items():
        titulo = key.replace('_', ' ').title()
        
        if isinstance(value, dict):
            html += f'<div class="seccion"><div class="seccion-titulo">{titulo}</div>'
            html += renderizar_contenido_json(value, nivel + 1)
            html += '</div>'
        elif isinstance(value, list):
            html += f'<div class="seccion"><div class="seccion-titulo">{titulo}</div><ul class="lista lista-viñetas">'
            for item in value:
                if isinstance(item, dict):
                    html += f'<li>{renderizar_contenido_json(item, nivel + 1)}</li>'
                else:
                    html += f'<li>{item}</li>'
            html += '</ul></div>'
        else:
            html += f'<p><strong>{titulo}:</strong> {value}</p>'
    
    return html
