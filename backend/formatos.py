# Módulo de generación de los 24 formatos de contratación pública
from datetime import datetime
from typing import Dict, Any, List, Optional
import locale

# Intentar configurar locale en español
try:
    locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_TIME, 'es_CO.UTF-8')
    except:
        pass

def formato_fecha(fecha_str: str) -> str:
    """Convierte fecha ISO a formato legible en español"""
    try:
        fecha = datetime.fromisoformat(fecha_str.replace('Z', '+00:00'))
        meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 
                 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
        return f"{fecha.day} de {meses[fecha.month-1]} de {fecha.year}"
    except:
        return fecha_str

def formato_moneda(valor: float) -> str:
    """Formatea valor como moneda colombiana: $1.234.567,89"""
    if valor is None:
        return "$0"
    # Separar parte entera y decimal
    parts = f"{valor:,.2f}".split(".")
    int_part = parts[0].replace(",", ".")  # Puntos para miles
    dec_part = parts[1] if len(parts) > 1 else "00"
    # Si no hay decimales significativos, no mostrarlos
    if dec_part == "00":
        return f"${int_part}"
    return f"${int_part},{dec_part}"

def formato_cedula(valor: str) -> str:
    """Formatea cédula con puntos: 12.345.678"""
    if not valor:
        return ""
    import re
    clean = re.sub(r'\D', '', str(valor))
    # Agregar puntos cada 3 dígitos desde la derecha
    result = ""
    for i, digit in enumerate(reversed(clean)):
        if i > 0 and i % 3 == 0:
            result = "." + result
        result = digit + result
    return result

def formato_nit(valor: str) -> str:
    """Formatea NIT con puntos y dígito de verificación: 123.456.789-0"""
    if not valor:
        return ""
    import re
    clean = re.sub(r'\D', '', str(valor))
    if len(clean) <= 1:
        return clean
    # El último dígito es el de verificación
    main_part = clean[:-1]
    verification = clean[-1]
    # Formatear parte principal con puntos
    formatted_main = ""
    for i, digit in enumerate(reversed(main_part)):
        if i > 0 and i % 3 == 0:
            formatted_main = "." + formatted_main
        formatted_main = digit + formatted_main
    return f"{formatted_main}-{verification}"

def numero_a_letras(numero: float) -> str:
    """Convierte número a letras (simplificado)"""
    unidades = ['', 'UN', 'DOS', 'TRES', 'CUATRO', 'CINCO', 'SEIS', 'SIETE', 'OCHO', 'NUEVE']
    decenas = ['', 'DIEZ', 'VEINTE', 'TREINTA', 'CUARENTA', 'CINCUENTA', 'SESENTA', 'SETENTA', 'OCHENTA', 'NOVENTA']
    centenas = ['', 'CIENTO', 'DOSCIENTOS', 'TRESCIENTOS', 'CUATROCIENTOS', 'QUINIENTOS', 'SEISCIENTOS', 'SETECIENTOS', 'OCHOCIENTOS', 'NOVECIENTOS']
    
    n = int(numero)
    if n == 0:
        return 'CERO PESOS M/CTE'
    
    resultado = ''
    millones = n // 1000000
    miles = (n % 1000000) // 1000
    resto = n % 1000
    
    if millones > 0:
        if millones == 1:
            resultado += 'UN MILLÓN '
        else:
            resultado += f'{convertir_centenas(millones, unidades, decenas, centenas)} MILLONES '
    
    if miles > 0:
        if miles == 1:
            resultado += 'MIL '
        else:
            resultado += f'{convertir_centenas(miles, unidades, decenas, centenas)} MIL '
    
    if resto > 0:
        resultado += convertir_centenas(resto, unidades, decenas, centenas)
    
    return resultado.strip() + ' PESOS M/CTE'

def convertir_centenas(n, unidades, decenas, centenas):
    if n == 0:
        return ''
    if n == 100:
        return 'CIEN'
    
    resultado = ''
    c = n // 100
    d = (n % 100) // 10
    u = n % 10
    
    if c > 0:
        resultado += centenas[c] + ' '
    
    if d == 1 and u > 0:
        especiales = ['ONCE', 'DOCE', 'TRECE', 'CATORCE', 'QUINCE']
        if u <= 5:
            resultado += especiales[u-1]
        else:
            resultado += f'DIECI{unidades[u]}'
        return resultado.strip()
    elif d == 2 and u > 0:
        resultado += f'VEINTI{unidades[u]}'
        return resultado.strip()
    else:
        if d > 0:
            resultado += decenas[d]
            if u > 0:
                resultado += ' Y '
        if u > 0:
            resultado += unidades[u]
    
    return resultado.strip()

# Lista de los 24 formatos
FORMATOS_LISTA = [
    {"id": 1, "nombre": "Estudios Previos", "codigo": "F01"},
    {"id": 2, "nombre": "Resolución de Apertura", "codigo": "F02"},
    {"id": 3, "nombre": "Invitación Pública", "codigo": "F03"},
    {"id": 4, "nombre": "Acta de Apertura del Proceso", "codigo": "F04"},
    {"id": 5, "nombre": "Acta Designación del Evaluador", "codigo": "F05"},
    {"id": 6, "nombre": "Presupuesto Oficial", "codigo": "F06"},
    {"id": 7, "nombre": "Acta Inicio Recepción Propuestas", "codigo": "F07"},
    {"id": 8, "nombre": "Acta Cierre y Apertura de Sobres", "codigo": "F08"},
    {"id": 9, "nombre": "Informe Recepción de Ofertas", "codigo": "F09"},
    {"id": 10, "nombre": "Evaluación y Publicación Resultados", "codigo": "F10"},
    {"id": 11, "nombre": "Acta Recepción Observaciones", "codigo": "F11"},
    {"id": 12, "nombre": "Respuesta a Observaciones", "codigo": "F12"},
    {"id": 13, "nombre": "Resolución de Adjudicación", "codigo": "F13"},
    {"id": 14, "nombre": "Comunicación Aceptación Oferta", "codigo": "F14"},
    {"id": 15, "nombre": "Contrato", "codigo": "F15"},
    {"id": 16, "nombre": "Anexo 1 - Especificaciones Técnicas", "codigo": "F16"},
    {"id": 17, "nombre": "Anexo 2 - Interventoría", "codigo": "F17"},
    {"id": 18, "nombre": "Acta de Inicio del Contrato", "codigo": "F18"},
    {"id": 19, "nombre": "Acta de Finalización", "codigo": "F19"},
    {"id": 20, "nombre": "Recibido a Satisfacción", "codigo": "F20"},
    {"id": 21, "nombre": "Acta de Liquidación", "codigo": "F21"},
    {"id": 22, "nombre": "Certificación de Experiencia", "codigo": "F22"},
    {"id": 23, "nombre": "Declaración No Inhabilidades", "codigo": "F23"},
    {"id": 24, "nombre": "Aceptación del Contrato", "codigo": "F24"},
]

def generar_formato(formato_id: int, proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict[str, Any]:
    """Genera el contenido de un formato específico"""
    
    generadores = {
        1: generar_estudios_previos,
        2: generar_resolucion_apertura,
        3: generar_invitacion_publica,
        4: generar_acta_apertura,
        5: generar_acta_evaluador,
        6: generar_presupuesto_oficial,
        7: generar_acta_recepcion_propuestas,
        8: generar_acta_cierre_sobres,
        9: generar_informe_ofertas,
        10: generar_evaluacion_resultados,
        11: generar_acta_observaciones,
        12: generar_respuesta_observaciones,
        13: generar_resolucion_adjudicacion,
        14: generar_comunicacion_aceptacion,
        15: generar_contrato,
        16: generar_anexo_especificaciones,
        17: generar_anexo_interventoria,
        18: generar_acta_inicio,
        19: generar_acta_finalizacion,
        20: generar_recibido_satisfaccion,
        21: generar_acta_liquidacion,
        22: generar_certificacion_experiencia,
        23: generar_declaracion_inhabilidades,
        24: generar_aceptacion_contrato,
    }
    
    generador = generadores.get(formato_id)
    if not generador:
        return {"error": "Formato no encontrado"}
    
    return generador(proceso, entidad, proveedor, items)

# ==================== FORMATO 1: ESTUDIOS PREVIOS ====================
def generar_estudios_previos(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ESTUDIOS PREVIOS",
        "formato_id": 1,
        "contenido": {
            "encabezado": {
                "entidad": entidad.get('nombre', ''),
                "nit": entidad.get('nit', ''),
                "municipio": entidad.get('municipio', ''),
            },
            "numero_proceso": proceso.get('numero_proceso', ''),
            "vigencia": proceso.get('vigencia', ''),
            "objeto": proceso.get('objeto_contrato', ''),
            "justificacion": f"La {entidad.get('nombre', '')} requiere la adquisición de bienes y/o servicios para garantizar la adecuada prestación del servicio educativo, de conformidad con lo establecido en la Ley 715 de 2001 y el Decreto 4791 de 2008.",
            "descripcion_necesidad": f"Se hace necesario contratar {proceso.get('objeto_contrato', '')} para el correcto funcionamiento de la institución educativa.",
            "especificaciones": items,
            "valor_estimado": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "valor_letras": numero_a_letras(proceso.get('valor_presupuestado', 0)),
            "forma_pago": "Un solo pago contra entrega a satisfacción de los bienes y/o servicios.",
            "plazo_ejecucion": f"{proceso.get('plazo_dias', 0)} días calendario",
            "cdp": proceso.get('cdp_numero', ''),
            "rubro": proceso.get('rubro_presupuestal', ''),
            "fuente": proceso.get('fuente_recursos', ''),
            "criterios_seleccion": [
                "Menor precio ofertado",
                "Cumplimiento de especificaciones técnicas",
                "Experiencia del proponente"
            ],
            "documentos_requeridos": [
                "Fotocopia de la cédula de ciudadanía",
                "RUT actualizado",
                "Certificado de antecedentes fiscales (Contraloría)",
                "Certificado de antecedentes disciplinarios (Procuraduría)",
                "Certificado de antecedentes judiciales (Policía)",
                "Certificación bancaria",
                "Propuesta económica"
            ],
            "fecha_elaboracion": formato_fecha(proceso.get('created_at', '')),
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
                "cargo": "Rector(a)"
            }
        }
    }

# ==================== FORMATO 2: RESOLUCIÓN DE APERTURA ====================
def generar_resolucion_apertura(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "RESOLUCIÓN DE APERTURA",
        "formato_id": 2,
        "contenido": {
            "encabezado": {
                "entidad": entidad.get('nombre', ''),
                "nit": entidad.get('nit', ''),
            },
            "numero_resolucion": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_apertura', '')),
            "considerandos": [
                f"Que la {entidad.get('nombre', '')} es una institución educativa oficial que maneja recursos del Fondo de Servicios Educativos.",
                "Que de conformidad con la Ley 715 de 2001 y el Decreto 4791 de 2008, los Fondos de Servicios Educativos son cuentas contables creadas como mecanismo de gestión presupuestal.",
                f"Que existe la necesidad de contratar {proceso.get('objeto_contrato', '')}.",
                f"Que se cuenta con disponibilidad presupuestal según CDP No. {proceso.get('cdp_numero', '')}.",
                "Que el régimen de contratación aplicable es el establecido en el Decreto 4791 de 2008."
            ],
            "resuelve": [
                f"ARTÍCULO PRIMERO: Ordenar la apertura del proceso de contratación No. {proceso.get('numero_proceso', '')} cuyo objeto es: {proceso.get('objeto_contrato', '')}.",
                f"ARTÍCULO SEGUNDO: El presupuesto oficial del proceso asciende a la suma de {formato_moneda(proceso.get('valor_presupuestado', 0))} ({numero_a_letras(proceso.get('valor_presupuestado', 0))}).",
                f"ARTÍCULO TERCERO: El plazo de ejecución del contrato será de {proceso.get('plazo_dias', 0)} días calendario.",
                f"ARTÍCULO CUARTO: La fecha de cierre del proceso será el {formato_fecha(proceso.get('fecha_cierre', ''))}.",
                "ARTÍCULO QUINTO: La presente resolución rige a partir de la fecha de su expedición."
            ],
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

# ==================== FORMATO 3: INVITACIÓN PÚBLICA ====================
def generar_invitacion_publica(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "INVITACIÓN PÚBLICA",
        "formato_id": 3,
        "contenido": {
            "encabezado": {
                "entidad": entidad.get('nombre', ''),
                "nit": entidad.get('nit', ''),
                "direccion": entidad.get('direccion', ''),
                "municipio": entidad.get('municipio', ''),
                "telefono": entidad.get('telefono', ''),
                "correo": entidad.get('correo', ''),
            },
            "numero_proceso": proceso.get('numero_proceso', ''),
            "objeto": proceso.get('objeto_contrato', ''),
            "presupuesto": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "presupuesto_letras": numero_a_letras(proceso.get('valor_presupuestado', 0)),
            "plazo": f"{proceso.get('plazo_dias', 0)} días calendario",
            "fecha_apertura": formato_fecha(proceso.get('fecha_apertura', '')),
            "fecha_cierre": formato_fecha(proceso.get('fecha_cierre', '')),
            "lugar_entrega_propuestas": f"Secretaría de la {entidad.get('nombre', '')}",
            "especificaciones": items,
            "requisitos_habilitantes": [
                "Persona natural o jurídica legalmente constituida",
                "No estar incurso en inhabilidades e incompatibilidades",
                "Estar inscrito en el RUT",
                "Contar con capacidad jurídica para contratar"
            ],
            "documentos_propuesta": [
                "Carta de presentación de la propuesta",
                "Fotocopia del documento de identidad",
                "RUT actualizado",
                "Certificados de antecedentes (Contraloría, Procuraduría, Policía)",
                "Propuesta económica en sobre cerrado",
                "Certificación bancaria",
                "Certificado de existencia y representación legal (personas jurídicas)"
            ],
            "criterios_evaluacion": [
                {"criterio": "Precio", "puntaje": "70 puntos"},
                {"criterio": "Garantía ofrecida", "puntaje": "20 puntos"},
                {"criterio": "Plazo de entrega", "puntaje": "10 puntos"}
            ],
            "cronograma": [
                {"actividad": "Publicación invitación", "fecha": formato_fecha(proceso.get('fecha_apertura', ''))},
                {"actividad": "Recepción de propuestas", "fecha": f"Hasta {formato_fecha(proceso.get('fecha_cierre', ''))}"},
                {"actividad": "Evaluación de propuestas", "fecha": "Dentro de los 3 días siguientes al cierre"},
                {"actividad": "Publicación evaluación", "fecha": "Dentro de los 5 días siguientes al cierre"},
                {"actividad": "Adjudicación", "fecha": "Dentro de los 8 días siguientes al cierre"}
            ],
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

# ==================== FORMATO 4: ACTA DE APERTURA ====================
def generar_acta_apertura(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE APERTURA DEL PROCESO DE CONTRATACIÓN",
        "formato_id": 4,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "nit": entidad.get('nit', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_apertura', '')),
            "hora": "08:00 a.m.",
            "lugar": f"Instalaciones de la {entidad.get('nombre', '')}",
            "objeto": proceso.get('objeto_contrato', ''),
            "presupuesto": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "asistentes": [
                {"nombre": entidad.get('rector_nombre', ''), "cargo": "Rector(a)", "cedula": entidad.get('rector_cedula', '')}
            ],
            "desarrollo": [
                "Se da inicio a la reunión con el fin de formalizar la apertura del proceso de contratación.",
                f"Se verifica la existencia del CDP No. {proceso.get('cdp_numero', '')} que respalda el proceso.",
                "Se revisan los estudios previos y se aprueban para dar inicio al proceso.",
                "Se aprueba el cronograma del proceso de contratación.",
                f"Se establece como fecha de cierre el {formato_fecha(proceso.get('fecha_cierre', ''))}."
            ],
            "compromisos": [
                "Publicar la invitación pública en lugar visible de la institución",
                "Recibir las propuestas hasta la fecha de cierre establecida",
                "Evaluar las propuestas de manera objetiva y transparente"
            ],
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

# ==================== FORMATO 5: ACTA DESIGNACIÓN EVALUADOR ====================
def generar_acta_evaluador(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE DESIGNACIÓN DEL COMITÉ EVALUADOR",
        "formato_id": 5,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_apertura', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "considerandos": [
                "Que se requiere designar un evaluador o comité evaluador para el proceso de contratación.",
                "Que el evaluador debe ser una persona idónea con conocimiento del objeto a contratar.",
                "Que se debe garantizar la transparencia y objetividad en la evaluación de las propuestas."
            ],
            "evaluador": {
                "nombre": proceso.get('evaluador_nombre', entidad.get('rector_nombre', '')),
                "cedula": proceso.get('evaluador_cedula', entidad.get('rector_cedula', '')),
                "cargo": "Evaluador Designado"
            },
            "funciones": [
                "Verificar el cumplimiento de los requisitos habilitantes de los proponentes",
                "Evaluar las propuestas técnicas y económicas",
                "Elaborar el informe de evaluación",
                "Recomendar la adjudicación o declaratoria de desierto del proceso"
            ],
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

# ==================== FORMATO 6: PRESUPUESTO OFICIAL ====================
def generar_presupuesto_oficial(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    total = sum(item.get('valor_total', 0) for item in items) if items else proceso.get('valor_presupuestado', 0)
    return {
        "titulo": "PRESUPUESTO OFICIAL",
        "formato_id": 6,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "nit": entidad.get('nit', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "objeto": proceso.get('objeto_contrato', ''),
            "vigencia": proceso.get('vigencia', ''),
            "items": items,
            "subtotal": formato_moneda(total),
            "iva": formato_moneda(0),
            "total": formato_moneda(total),
            "total_letras": numero_a_letras(total),
            "cdp": proceso.get('cdp_numero', ''),
            "rubro": proceso.get('rubro_presupuestal', ''),
            "fuente": proceso.get('fuente_recursos', ''),
            "nota": "Los precios incluyen todos los costos directos e indirectos, impuestos y demás erogaciones necesarias para el cumplimiento del objeto contractual.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

# ==================== FORMATO 7-24: Resto de formatos ====================
def generar_acta_recepcion_propuestas(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE INICIO PARA RECEPCIÓN DE PROPUESTAS",
        "formato_id": 7,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_apertura', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "lugar": f"Secretaría de la {entidad.get('nombre', '')}",
            "hora_inicio": "08:00 a.m.",
            "hora_cierre": "04:00 p.m.",
            "fecha_cierre": formato_fecha(proceso.get('fecha_cierre', '')),
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_acta_cierre_sobres(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE CIERRE Y APERTURA DE SOBRES",
        "formato_id": 8,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_cierre', '')),
            "hora": "04:00 p.m.",
            "objeto": proceso.get('objeto_contrato', ''),
            "propuestas_recibidas": [],
            "observaciones": "Se procede a la apertura de los sobres en presencia de los interesados.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_informe_ofertas(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "INFORME DE RECEPCIÓN DE OFERTAS",
        "formato_id": 9,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_cierre', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "ofertas": [],
            "resumen": "Se relacionan las ofertas recibidas dentro del término establecido.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_evaluacion_resultados(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    # Obtener ofertas del proceso
    ofertas = proceso.get('ofertas', [])
    
    # Generar evaluaciones con las ofertas registradas
    evaluaciones = []
    for oferta in ofertas:
        evaluaciones.append({
            "proveedor": oferta.get('proveedor_nombre', ''),
            "documento": formato_cedula(oferta.get('proveedor_documento', '')) if oferta.get('proveedor_tipo') == 'natural' else formato_nit(oferta.get('proveedor_documento', '')),
            "valor_ofertado": formato_moneda(oferta.get('valor_ofertado', 0)),
            "calificacion": f"{oferta.get('calificacion', 0)}%",
            "cumple": "SÍ" if oferta.get('cumple_requisitos', True) else "NO",
            "observaciones": oferta.get('observaciones', '')
        })
    
    # Ordenar por calificación descendente
    evaluaciones_ordenadas = sorted(ofertas, key=lambda x: x.get('calificacion', 0), reverse=True)
    
    # Determinar recomendación
    recomendacion = ""
    if evaluaciones_ordenadas:
        mejor = evaluaciones_ordenadas[0]
        recomendacion = f"Se recomienda adjudicar el proceso al proveedor {mejor.get('proveedor_nombre', '')} con documento {mejor.get('proveedor_documento', '')} por obtener el mayor puntaje de evaluación ({mejor.get('calificacion', 0)}%)."
    
    return {
        "titulo": "EVALUACIÓN Y PUBLICACIÓN DE RESULTADOS",
        "formato_id": 10,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha_evaluacion": formato_fecha(proceso.get('fecha_cierre', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "criterios": [
                {"criterio": "Cumplimiento requisitos habilitantes", "peso": "Habilitante"},
                {"criterio": "Precio", "peso": "70%"},
                {"criterio": "Garantía", "peso": "20%"},
                {"criterio": "Plazo de entrega", "peso": "10%"}
            ],
            "evaluaciones": evaluaciones,
            "recomendacion": recomendacion,
            "evaluador": {
                "nombre": proceso.get('evaluador_nombre', entidad.get('rector_nombre', '')),
                "cedula": proceso.get('evaluador_cedula', entidad.get('rector_cedula', '')),
            },
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_acta_observaciones(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE INICIO A RECEPCIÓN DE OBSERVACIONES",
        "formato_id": 11,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha_inicio": formato_fecha(proceso.get('fecha_cierre', '')),
            "fecha_cierre_obs": "3 días hábiles después de la publicación de resultados",
            "objeto": proceso.get('objeto_contrato', ''),
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_respuesta_observaciones(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "RESPUESTA A LAS OBSERVACIONES",
        "formato_id": 12,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_adjudicacion', proceso.get('fecha_cierre', ''))),
            "objeto": proceso.get('objeto_contrato', ''),
            "observaciones_recibidas": [],
            "respuestas": [],
            "conclusion": "Se da respuesta a las observaciones presentadas y se procede con el proceso de contratación.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_resolucion_adjudicacion(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "RESOLUCIÓN DE ADJUDICACIÓN",
        "formato_id": 13,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "nit": entidad.get('nit', ''),
            "numero_resolucion": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_adjudicacion', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "valor": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "valor_letras": numero_a_letras(proceso.get('valor_presupuestado', 0)),
            "adjudicatario": proveedor if proveedor else {},
            "considerandos": [
                f"Que se adelantó el proceso de contratación No. {proceso.get('numero_proceso', '')}.",
                "Que se recibieron y evaluaron las propuestas presentadas.",
                "Que la propuesta seleccionada cumple con los requisitos establecidos y ofrece las mejores condiciones."
            ],
            "resuelve": [
                f"ARTÍCULO PRIMERO: Adjudicar el proceso de contratación No. {proceso.get('numero_proceso', '')}.",
                "ARTÍCULO SEGUNDO: El contratista deberá suscribir el contrato dentro de los 3 días siguientes a la comunicación de la adjudicación.",
                "ARTÍCULO TERCERO: La presente resolución rige a partir de la fecha de su expedición."
            ],
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_comunicacion_aceptacion(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "COMUNICACIÓN DE ACEPTACIÓN DE LA OFERTA",
        "formato_id": 14,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "fecha": formato_fecha(proceso.get('fecha_adjudicacion', '')),
            "numero_proceso": proceso.get('numero_proceso', ''),
            "objeto": proceso.get('objeto_contrato', ''),
            "valor": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "plazo": f"{proceso.get('plazo_dias', 0)} días calendario",
            "contratista": proveedor if proveedor else {},
            "mensaje": "Se comunica la aceptación de su oferta y se le convoca a la firma del contrato.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_contrato(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "CONTRATO DE SUMINISTRO/PRESTACIÓN DE SERVICIOS",
        "formato_id": 15,
        "contenido": {
            "numero_contrato": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_adjudicacion', '')),
            "contratante": {
                "nombre": entidad.get('nombre', ''),
                "nit": entidad.get('nit', ''),
                "representante": entidad.get('rector_nombre', ''),
                "cedula_rep": entidad.get('rector_cedula', ''),
                "direccion": entidad.get('direccion', ''),
                "municipio": entidad.get('municipio', ''),
            },
            "contratista": proveedor if proveedor else {},
            "clausulas": {
                "objeto": proceso.get('objeto_contrato', ''),
                "valor": formato_moneda(proceso.get('valor_presupuestado', 0)),
                "valor_letras": numero_a_letras(proceso.get('valor_presupuestado', 0)),
                "plazo": f"{proceso.get('plazo_dias', 0)} días calendario",
                "forma_pago": "Un solo pago contra entrega a satisfacción",
                "obligaciones_contratista": [
                    "Cumplir con el objeto del contrato",
                    "Entregar los bienes/servicios en las condiciones pactadas",
                    "Responder por la calidad de los bienes/servicios",
                    "Cumplir con las normas de seguridad y salud en el trabajo"
                ],
                "obligaciones_contratante": [
                    "Pagar el valor del contrato en los términos pactados",
                    "Facilitar el acceso del contratista para la ejecución del contrato",
                    "Realizar la supervisión del contrato"
                ],
                "supervision": proceso.get('interventor_nombre', entidad.get('rector_nombre', '')),
                "cdp": proceso.get('cdp_numero', ''),
                "rubro": proceso.get('rubro_presupuestal', '')
            },
            "items": items,
            "firmas": {
                "contratante": {
                    "nombre": entidad.get('rector_nombre', ''),
                    "cedula": entidad.get('rector_cedula', ''),
                    "cargo": "Rector(a)"
                },
                "contratista": proveedor if proveedor else {}
            }
        }
    }

def generar_anexo_especificaciones(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ANEXO 1 - ESPECIFICACIONES TÉCNICAS",
        "formato_id": 16,
        "contenido": {
            "numero_contrato": proceso.get('numero_proceso', ''),
            "objeto": proceso.get('objeto_contrato', ''),
            "items": items,
            "condiciones_entrega": [
                "Los bienes deberán ser entregados en las instalaciones de la institución",
                "El contratista asume los costos de transporte",
                "Los bienes deben cumplir con las especificaciones técnicas descritas"
            ],
            "garantia": "Mínimo 6 meses por defectos de fabricación",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            },
            "contratista": proveedor if proveedor else {}
        }
    }

def generar_anexo_interventoria(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ANEXO 2 - INTERVENTORÍA Y SUPERVISIÓN",
        "formato_id": 17,
        "contenido": {
            "numero_contrato": proceso.get('numero_proceso', ''),
            "interventor": {
                "nombre": proceso.get('interventor_nombre', entidad.get('rector_nombre', '')),
                "cedula": proceso.get('interventor_cedula', entidad.get('rector_cedula', '')),
                "cargo": "Supervisor del Contrato"
            },
            "funciones": [
                "Verificar el cumplimiento del objeto contractual",
                "Aprobar las entregas parciales o totales",
                "Elaborar las actas de recibo",
                "Informar al ordenador del gasto sobre la ejecución del contrato",
                "Certificar el cumplimiento para efectos de pago"
            ],
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_acta_inicio(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE INICIO DEL CONTRATO",
        "formato_id": 18,
        "contenido": {
            "numero_contrato": proceso.get('numero_proceso', ''),
            "fecha_inicio": formato_fecha(proceso.get('fecha_inicio_contrato', proceso.get('fecha_adjudicacion', ''))),
            "fecha_terminacion": formato_fecha(proceso.get('fecha_fin_contrato', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "valor": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "plazo": f"{proceso.get('plazo_dias', 0)} días calendario",
            "contratista": proveedor if proveedor else {},
            "supervisor": {
                "nombre": proceso.get('interventor_nombre', entidad.get('rector_nombre', '')),
                "cedula": proceso.get('interventor_cedula', entidad.get('rector_cedula', '')),
            },
            "compromisos": [
                "Se da inicio formal a la ejecución del contrato",
                "El contratista se compromete a cumplir con el objeto en el plazo establecido",
                "El supervisor realizará el seguimiento correspondiente"
            ],
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_acta_finalizacion(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE FINALIZACIÓN DEL CONTRATO",
        "formato_id": 19,
        "contenido": {
            "numero_contrato": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_fin_contrato', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "valor_contrato": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "valor_ejecutado": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "contratista": proveedor if proveedor else {},
            "observaciones": "El contratista cumplió con el objeto del contrato a satisfacción de la entidad.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_recibido_satisfaccion(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "CERTIFICADO DE RECIBIDO A SATISFACCIÓN",
        "formato_id": 20,
        "contenido": {
            "numero_contrato": proceso.get('numero_proceso', ''),
            "fecha": formato_fecha(proceso.get('fecha_fin_contrato', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "contratista": proveedor if proveedor else {},
            "items_recibidos": items,
            "certificacion": "Se certifica que los bienes y/o servicios fueron recibidos a entera satisfacción, cumpliendo con las especificaciones técnicas y condiciones pactadas en el contrato.",
            "supervisor": {
                "nombre": proceso.get('interventor_nombre', entidad.get('rector_nombre', '')),
                "cedula": proceso.get('interventor_cedula', entidad.get('rector_cedula', '')),
            },
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_acta_liquidacion(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "ACTA DE LIQUIDACIÓN DEL CONTRATO",
        "formato_id": 21,
        "contenido": {
            "numero_contrato": proceso.get('numero_proceso', ''),
            "fecha_liquidacion": formato_fecha(proceso.get('fecha_fin_contrato', '')),
            "objeto": proceso.get('objeto_contrato', ''),
            "valor_contrato": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "valor_ejecutado": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "saldo_a_favor": formato_moneda(0),
            "contratista": proveedor if proveedor else {},
            "resumen_ejecucion": [
                "El contrato se ejecutó en su totalidad",
                "Se recibieron los bienes/servicios a satisfacción",
                "Se realizaron los pagos correspondientes",
                "No existen obligaciones pendientes entre las partes"
            ],
            "declaracion": "Las partes declaran que se encuentran a paz y salvo por todo concepto derivado del presente contrato.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_certificacion_experiencia(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "CERTIFICACIÓN DE EXPERIENCIA",
        "formato_id": 22,
        "contenido": {
            "entidad": entidad.get('nombre', ''),
            "nit": entidad.get('nit', ''),
            "fecha": formato_fecha(proceso.get('fecha_fin_contrato', '')),
            "contratista": proveedor if proveedor else {},
            "numero_contrato": proceso.get('numero_proceso', ''),
            "objeto": proceso.get('objeto_contrato', ''),
            "valor": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "fecha_inicio": formato_fecha(proceso.get('fecha_inicio_contrato', '')),
            "fecha_fin": formato_fecha(proceso.get('fecha_fin_contrato', '')),
            "calificacion": "El contratista cumplió satisfactoriamente con las obligaciones contractuales.",
            "rector": {
                "nombre": entidad.get('rector_nombre', ''),
                "cedula": entidad.get('rector_cedula', ''),
            }
        }
    }

def generar_declaracion_inhabilidades(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "DECLARACIÓN JURAMENTADA DE NO INHABILIDADES E INCOMPATIBILIDADES",
        "formato_id": 23,
        "contenido": {
            "fecha": formato_fecha(proceso.get('fecha_adjudicacion', '')),
            "contratista": proveedor if proveedor else {},
            "declaracion": [
                "Que no me encuentro incurso en ninguna de las causales de inhabilidad e incompatibilidad establecidas en la Constitución Política y en la Ley.",
                "Que no me encuentro reportado en el Boletín de Responsables Fiscales de la Contraloría General de la República.",
                "Que no tengo antecedentes disciplinarios ante la Procuraduría General de la Nación.",
                "Que no tengo antecedentes judiciales.",
                "Que toda la información suministrada es veraz y puede ser verificada."
            ],
            "numero_proceso": proceso.get('numero_proceso', ''),
            "objeto": proceso.get('objeto_contrato', '')
        }
    }

def generar_aceptacion_contrato(proceso: Dict, entidad: Dict, proveedor: Optional[Dict], items: List[Dict]) -> Dict:
    return {
        "titulo": "CARTA DE ACEPTACIÓN DEL CONTRATO",
        "formato_id": 24,
        "contenido": {
            "fecha": formato_fecha(proceso.get('fecha_adjudicacion', '')),
            "entidad": entidad.get('nombre', ''),
            "numero_contrato": proceso.get('numero_proceso', ''),
            "objeto": proceso.get('objeto_contrato', ''),
            "valor": formato_moneda(proceso.get('valor_presupuestado', 0)),
            "plazo": f"{proceso.get('plazo_dias', 0)} días calendario",
            "contratista": proveedor if proveedor else {},
            "declaracion": [
                "He leído y entendido todas las cláusulas del contrato.",
                "Acepto las obligaciones establecidas en el mismo.",
                "Me comprometo a cumplir con el objeto contractual en los términos pactados.",
                "Declaro que cuento con la capacidad técnica y financiera para ejecutar el contrato."
            ]
        }
    }
