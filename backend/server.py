from fastapi import FastAPI, APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone, date
import secrets

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI(title="Sistema de Contratación Pública")

# Create router with /api prefix
api_router = APIRouter(prefix="/api")

# Security
security = HTTPBasic()

# Hardcoded credentials
VALID_USERNAME = "gerencia@afinsas"
VALID_PASSWORD = "98564132"

def verify_credentials(credentials: HTTPBasicCredentials = Depends(security)):
    correct_username = secrets.compare_digest(credentials.username, VALID_USERNAME)
    correct_password = secrets.compare_digest(credentials.password, VALID_PASSWORD)
    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

# ==================== MODELS ====================

# Entidad (Institución Educativa)
class Entidad(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    nombre: str
    nit: str
    codigo_dane: Optional[str] = None
    direccion: str
    municipio: str
    departamento: str
    telefono: Optional[str] = None
    correo: str
    rector_nombre: str
    rector_cedula: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class EntidadCreate(BaseModel):
    nombre: str
    nit: str
    codigo_dane: Optional[str] = None
    direccion: str
    municipio: str
    departamento: str
    telefono: Optional[str] = None
    correo: str
    rector_nombre: str
    rector_cedula: str

class EntidadUpdate(BaseModel):
    nombre: Optional[str] = None
    nit: Optional[str] = None
    codigo_dane: Optional[str] = None
    direccion: Optional[str] = None
    municipio: Optional[str] = None
    departamento: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    rector_nombre: Optional[str] = None
    rector_cedula: Optional[str] = None

# Proveedor
class Proveedor(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    tipo_persona: str  # natural o juridica
    razon_social: str
    nit: str
    representante_legal: Optional[str] = None
    cedula_representante: Optional[str] = None
    direccion: str
    municipio: str
    departamento: str
    telefono: Optional[str] = None
    correo: str
    actividad_economica: Optional[str] = None
    banco: Optional[str] = None
    tipo_cuenta: Optional[str] = None
    numero_cuenta: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ProveedorCreate(BaseModel):
    tipo_persona: str
    razon_social: str
    nit: str
    representante_legal: Optional[str] = None
    cedula_representante: Optional[str] = None
    direccion: str
    municipio: str
    departamento: str
    telefono: Optional[str] = None
    correo: str
    actividad_economica: Optional[str] = None
    banco: Optional[str] = None
    tipo_cuenta: Optional[str] = None
    numero_cuenta: Optional[str] = None

class ProveedorUpdate(BaseModel):
    tipo_persona: Optional[str] = None
    razon_social: Optional[str] = None
    nit: Optional[str] = None
    representante_legal: Optional[str] = None
    cedula_representante: Optional[str] = None
    direccion: Optional[str] = None
    municipio: Optional[str] = None
    departamento: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    actividad_economica: Optional[str] = None
    banco: Optional[str] = None
    tipo_cuenta: Optional[str] = None
    numero_cuenta: Optional[str] = None

# Item de Cotización
class ItemCotizacion(BaseModel):
    descripcion: str
    cantidad: int
    unidad: str
    valor_unitario: float
    valor_total: float

# Proceso de Contratación
class ProcesoContratacion(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    numero_proceso: str
    entidad_id: str
    objeto_contrato: str
    tipo_contrato: str
    valor_presupuestado: float
    cdp_numero: str
    rcp_numero: Optional[str] = None
    plazo_dias: int
    fecha_apertura: str
    fecha_cierre: str
    fecha_adjudicacion: Optional[str] = None
    fecha_inicio_contrato: Optional[str] = None
    fecha_fin_contrato: Optional[str] = None
    estado: str = "borrador"  # borrador, publicado, en_evaluacion, adjudicado, en_ejecucion, finalizado, liquidado
    proveedor_adjudicado_id: Optional[str] = None
    items_cotizacion: List[ItemCotizacion] = []
    vigencia: str
    rubro_presupuestal: str = "2.1.2.02.02.008.03 Materiales y Suministros"
    fuente_recursos: str = "02. Recursos de gratuidad"
    evaluador_nombre: Optional[str] = None
    evaluador_cedula: Optional[str] = None
    interventor_nombre: Optional[str] = None
    interventor_cedula: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ProcesoContratacionCreate(BaseModel):
    entidad_id: str
    objeto_contrato: str
    tipo_contrato: str
    valor_presupuestado: float
    cdp_numero: str
    plazo_dias: int
    fecha_apertura: str
    fecha_cierre: str
    items_cotizacion: List[ItemCotizacion] = []
    vigencia: str
    rubro_presupuestal: str = "2.1.2.02.02.008.03 Materiales y Suministros"
    fuente_recursos: str = "02. Recursos de gratuidad"

class ProcesoContratacionUpdate(BaseModel):
    objeto_contrato: Optional[str] = None
    tipo_contrato: Optional[str] = None
    valor_presupuestado: Optional[float] = None
    cdp_numero: Optional[str] = None
    rcp_numero: Optional[str] = None
    plazo_dias: Optional[int] = None
    fecha_apertura: Optional[str] = None
    fecha_cierre: Optional[str] = None
    fecha_adjudicacion: Optional[str] = None
    fecha_inicio_contrato: Optional[str] = None
    fecha_fin_contrato: Optional[str] = None
    estado: Optional[str] = None
    proveedor_adjudicado_id: Optional[str] = None
    items_cotizacion: Optional[List[ItemCotizacion]] = None
    vigencia: Optional[str] = None
    rubro_presupuestal: Optional[str] = None
    fuente_recursos: Optional[str] = None
    evaluador_nombre: Optional[str] = None
    evaluador_cedula: Optional[str] = None
    interventor_nombre: Optional[str] = None
    interventor_cedula: Optional[str] = None

# Propuesta de Proveedor
class Propuesta(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    proceso_id: str
    proveedor_id: str
    valor_propuesta: float
    fecha_presentacion: str
    estado: str = "presentada"  # presentada, evaluada, aceptada, rechazada
    puntaje_economico: float = 0
    puntaje_legal: float = 0
    puntaje_garantia: float = 0
    puntaje_total: float = 0
    observaciones: Optional[str] = None
    documentos_cumple: dict = {}
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PropuestaCreate(BaseModel):
    proceso_id: str
    proveedor_id: str
    valor_propuesta: float
    fecha_presentacion: str
    documentos_cumple: dict = {}

class PropuestaUpdate(BaseModel):
    valor_propuesta: Optional[float] = None
    estado: Optional[str] = None
    puntaje_economico: Optional[float] = None
    puntaje_legal: Optional[float] = None
    puntaje_garantia: Optional[float] = None
    puntaje_total: Optional[float] = None
    observaciones: Optional[str] = None
    documentos_cumple: Optional[dict] = None

# ==================== HELPER FUNCTIONS ====================

def serialize_doc(doc):
    """Convert MongoDB document to dict, handling datetime serialization"""
    if doc is None:
        return None
    if isinstance(doc.get('created_at'), str):
        doc['created_at'] = datetime.fromisoformat(doc['created_at'])
    if isinstance(doc.get('updated_at'), str):
        doc['updated_at'] = datetime.fromisoformat(doc['updated_at'])
    return doc

async def generate_numero_proceso(entidad_id: str, vigencia: str) -> str:
    """Generate process number like 202504-811020022"""
    entidad = await db.entidades.find_one({"id": entidad_id}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    
    # Count existing processes for this year
    count = await db.procesos.count_documents({"vigencia": vigencia})
    sequence = str(count + 1).zfill(2)
    
    nit_clean = entidad['nit'].replace('-', '').replace('.', '')
    return f"{vigencia}{sequence}-{nit_clean}"

# ==================== AUTH ENDPOINTS ====================

@api_router.post("/auth/login")
async def login(credentials: HTTPBasicCredentials = Depends(security)):
    verify_credentials(credentials)
    return {"message": "Login exitoso", "username": credentials.username}

@api_router.get("/auth/verify")
async def verify_auth(username: str = Depends(verify_credentials)):
    return {"authenticated": True, "username": username}

# ==================== ENTIDADES ENDPOINTS ====================

@api_router.post("/entidades", response_model=Entidad)
async def create_entidad(entidad_data: EntidadCreate, username: str = Depends(verify_credentials)):
    entidad = Entidad(**entidad_data.model_dump())
    doc = entidad.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.entidades.insert_one(doc)
    return entidad

@api_router.get("/entidades", response_model=List[Entidad])
async def get_entidades(username: str = Depends(verify_credentials)):
    entidades = await db.entidades.find({}, {"_id": 0}).to_list(1000)
    for e in entidades:
        serialize_doc(e)
    return entidades

@api_router.get("/entidades/{entidad_id}", response_model=Entidad)
async def get_entidad(entidad_id: str, username: str = Depends(verify_credentials)):
    entidad = await db.entidades.find_one({"id": entidad_id}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    return serialize_doc(entidad)

@api_router.put("/entidades/{entidad_id}", response_model=Entidad)
async def update_entidad(entidad_id: str, entidad_data: EntidadUpdate, username: str = Depends(verify_credentials)):
    update_data = {k: v for k, v in entidad_data.model_dump().items() if v is not None}
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    result = await db.entidades.update_one(
        {"id": entidad_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    
    entidad = await db.entidades.find_one({"id": entidad_id}, {"_id": 0})
    return serialize_doc(entidad)

@api_router.delete("/entidades/{entidad_id}")
async def delete_entidad(entidad_id: str, username: str = Depends(verify_credentials)):
    result = await db.entidades.delete_one({"id": entidad_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    return {"message": "Entidad eliminada exitosamente"}

# ==================== PROVEEDORES ENDPOINTS ====================

@api_router.post("/proveedores", response_model=Proveedor)
async def create_proveedor(proveedor_data: ProveedorCreate, username: str = Depends(verify_credentials)):
    proveedor = Proveedor(**proveedor_data.model_dump())
    doc = proveedor.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.proveedores.insert_one(doc)
    return proveedor

@api_router.get("/proveedores", response_model=List[Proveedor])
async def get_proveedores(username: str = Depends(verify_credentials)):
    proveedores = await db.proveedores.find({}, {"_id": 0}).to_list(1000)
    for p in proveedores:
        serialize_doc(p)
    return proveedores

@api_router.get("/proveedores/{proveedor_id}", response_model=Proveedor)
async def get_proveedor(proveedor_id: str, username: str = Depends(verify_credentials)):
    proveedor = await db.proveedores.find_one({"id": proveedor_id}, {"_id": 0})
    if not proveedor:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    return serialize_doc(proveedor)

@api_router.put("/proveedores/{proveedor_id}", response_model=Proveedor)
async def update_proveedor(proveedor_id: str, proveedor_data: ProveedorUpdate, username: str = Depends(verify_credentials)):
    update_data = {k: v for k, v in proveedor_data.model_dump().items() if v is not None}
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    result = await db.proveedores.update_one(
        {"id": proveedor_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    
    proveedor = await db.proveedores.find_one({"id": proveedor_id}, {"_id": 0})
    return serialize_doc(proveedor)

@api_router.delete("/proveedores/{proveedor_id}")
async def delete_proveedor(proveedor_id: str, username: str = Depends(verify_credentials)):
    result = await db.proveedores.delete_one({"id": proveedor_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    return {"message": "Proveedor eliminado exitosamente"}

# ==================== PROCESOS ENDPOINTS ====================

@api_router.post("/procesos", response_model=ProcesoContratacion)
async def create_proceso(proceso_data: ProcesoContratacionCreate, username: str = Depends(verify_credentials)):
    # Generate process number
    numero_proceso = await generate_numero_proceso(proceso_data.entidad_id, proceso_data.vigencia)
    
    proceso = ProcesoContratacion(
        numero_proceso=numero_proceso,
        **proceso_data.model_dump()
    )
    doc = proceso.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.procesos.insert_one(doc)
    return proceso

@api_router.get("/procesos", response_model=List[ProcesoContratacion])
async def get_procesos(username: str = Depends(verify_credentials)):
    procesos = await db.procesos.find({}, {"_id": 0}).to_list(1000)
    for p in procesos:
        serialize_doc(p)
    return procesos

@api_router.get("/procesos/{proceso_id}", response_model=ProcesoContratacion)
async def get_proceso(proceso_id: str, username: str = Depends(verify_credentials)):
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    return serialize_doc(proceso)

@api_router.put("/procesos/{proceso_id}", response_model=ProcesoContratacion)
async def update_proceso(proceso_id: str, proceso_data: ProcesoContratacionUpdate, username: str = Depends(verify_credentials)):
    update_data = {k: v for k, v in proceso_data.model_dump().items() if v is not None}
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    result = await db.procesos.update_one(
        {"id": proceso_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    return serialize_doc(proceso)

@api_router.delete("/procesos/{proceso_id}")
async def delete_proceso(proceso_id: str, username: str = Depends(verify_credentials)):
    result = await db.procesos.delete_one({"id": proceso_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    return {"message": "Proceso eliminado exitosamente"}

# ==================== PROPUESTAS ENDPOINTS ====================

@api_router.post("/propuestas", response_model=Propuesta)
async def create_propuesta(propuesta_data: PropuestaCreate, username: str = Depends(verify_credentials)):
    propuesta = Propuesta(**propuesta_data.model_dump())
    doc = propuesta.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.propuestas.insert_one(doc)
    return propuesta

@api_router.get("/propuestas", response_model=List[Propuesta])
async def get_propuestas(proceso_id: Optional[str] = None, username: str = Depends(verify_credentials)):
    query = {}
    if proceso_id:
        query["proceso_id"] = proceso_id
    propuestas = await db.propuestas.find(query, {"_id": 0}).to_list(1000)
    for p in propuestas:
        serialize_doc(p)
    return propuestas

@api_router.get("/propuestas/{propuesta_id}", response_model=Propuesta)
async def get_propuesta(propuesta_id: str, username: str = Depends(verify_credentials)):
    propuesta = await db.propuestas.find_one({"id": propuesta_id}, {"_id": 0})
    if not propuesta:
        raise HTTPException(status_code=404, detail="Propuesta no encontrada")
    return serialize_doc(propuesta)

@api_router.put("/propuestas/{propuesta_id}", response_model=Propuesta)
async def update_propuesta(propuesta_id: str, propuesta_data: PropuestaUpdate, username: str = Depends(verify_credentials)):
    update_data = {k: v for k, v in propuesta_data.model_dump().items() if v is not None}
    
    result = await db.propuestas.update_one(
        {"id": propuesta_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Propuesta no encontrada")
    
    propuesta = await db.propuestas.find_one({"id": propuesta_id}, {"_id": 0})
    return serialize_doc(propuesta)

@api_router.delete("/propuestas/{propuesta_id}")
async def delete_propuesta(propuesta_id: str, username: str = Depends(verify_credentials)):
    result = await db.propuestas.delete_one({"id": propuesta_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Propuesta no encontrada")
    return {"message": "Propuesta eliminada exitosamente"}

# ==================== FORMATOS ENDPOINTS ====================

@api_router.get("/procesos/{proceso_id}/formatos")
async def get_formatos_proceso(proceso_id: str, username: str = Depends(verify_credentials)):
    """Get all 24 formats data for a process"""
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    entidad = await db.entidades.find_one({"id": proceso['entidad_id']}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    
    proveedor = None
    if proceso.get('proveedor_adjudicado_id'):
        proveedor = await db.proveedores.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
    
    propuestas = await db.propuestas.find({"proceso_id": proceso_id}, {"_id": 0}).to_list(100)
    
    return {
        "proceso": proceso,
        "entidad": entidad,
        "proveedor_adjudicado": proveedor,
        "propuestas": propuestas,
        "formatos_disponibles": [
            {"id": 1, "nombre": "Estudios Previos", "disponible": True},
            {"id": 2, "nombre": "Resolución de Apertura", "disponible": True},
            {"id": 3, "nombre": "Invitación Pública", "disponible": True},
            {"id": 4, "nombre": "Acta de Apertura del Proceso", "disponible": True},
            {"id": 5, "nombre": "Acta Designación del Evaluador", "disponible": True},
            {"id": 6, "nombre": "Presupuesto Oficial", "disponible": True},
            {"id": 7, "nombre": "Acta Inicio Recepción Propuestas", "disponible": True},
            {"id": 8, "nombre": "Acta Cierre y Apertura de Sobres", "disponible": proceso['estado'] not in ['borrador', 'publicado']},
            {"id": 9, "nombre": "Informe Recepción de Ofertas", "disponible": proceso['estado'] not in ['borrador', 'publicado']},
            {"id": 10, "nombre": "Evaluación y Publicación Resultados", "disponible": proceso['estado'] not in ['borrador', 'publicado']},
            {"id": 11, "nombre": "Acta Recepción Observaciones", "disponible": proceso['estado'] not in ['borrador', 'publicado']},
            {"id": 12, "nombre": "Respuesta a Observaciones", "disponible": proceso['estado'] not in ['borrador', 'publicado']},
            {"id": 13, "nombre": "Resolución de Adjudicación", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 14, "nombre": "Comunicación Aceptación Oferta", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 15, "nombre": "Contrato", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 16, "nombre": "Anexo 1 - Especificaciones Técnicas", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 17, "nombre": "Anexo 2 - Interventoría", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 18, "nombre": "Acta de Inicio", "disponible": proceso['estado'] in ['en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 19, "nombre": "Acta de Finalización", "disponible": proceso['estado'] in ['finalizado', 'liquidado']},
            {"id": 20, "nombre": "Recibido a Satisfacción", "disponible": proceso['estado'] in ['finalizado', 'liquidado']},
            {"id": 21, "nombre": "Acta de Liquidación", "disponible": proceso['estado'] == 'liquidado'},
            {"id": 22, "nombre": "Certificación de Experiencia", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 23, "nombre": "Declaración No Inhabilidades", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']},
            {"id": 24, "nombre": "Aceptación del Contrato", "disponible": proceso['estado'] in ['adjudicado', 'en_ejecucion', 'finalizado', 'liquidado']}
        ]
    }

@api_router.get("/procesos/{proceso_id}/formato/{formato_id}")
async def get_formato_detalle(proceso_id: str, formato_id: int, username: str = Depends(verify_credentials)):
    """Get specific format data for generating document"""
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    entidad = await db.entidades.find_one({"id": proceso['entidad_id']}, {"_id": 0})
    proveedor = None
    if proceso.get('proveedor_adjudicado_id'):
        proveedor = await db.proveedores.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
    
    propuestas = await db.propuestas.find({"proceso_id": proceso_id}, {"_id": 0}).to_list(100)
    
    # Get proveedor info for each propuesta
    propuestas_con_proveedor = []
    for prop in propuestas:
        prov = await db.proveedores.find_one({"id": prop['proveedor_id']}, {"_id": 0})
        propuestas_con_proveedor.append({
            **prop,
            "proveedor": prov
        })
    
    return {
        "formato_id": formato_id,
        "proceso": proceso,
        "entidad": entidad,
        "proveedor_adjudicado": proveedor,
        "propuestas": propuestas_con_proveedor
    }

# ==================== DASHBOARD STATS ====================

@api_router.get("/dashboard/stats")
async def get_dashboard_stats(username: str = Depends(verify_credentials)):
    entidades_count = await db.entidades.count_documents({})
    proveedores_count = await db.proveedores.count_documents({})
    procesos_count = await db.procesos.count_documents({})
    
    procesos_por_estado = {
        "borrador": await db.procesos.count_documents({"estado": "borrador"}),
        "publicado": await db.procesos.count_documents({"estado": "publicado"}),
        "en_evaluacion": await db.procesos.count_documents({"estado": "en_evaluacion"}),
        "adjudicado": await db.procesos.count_documents({"estado": "adjudicado"}),
        "en_ejecucion": await db.procesos.count_documents({"estado": "en_ejecucion"}),
        "finalizado": await db.procesos.count_documents({"estado": "finalizado"}),
        "liquidado": await db.procesos.count_documents({"estado": "liquidado"})
    }
    
    return {
        "entidades": entidades_count,
        "proveedores": proveedores_count,
        "procesos": procesos_count,
        "procesos_por_estado": procesos_por_estado
    }

# ==================== ROOT ENDPOINT ====================

@api_router.get("/")
async def root():
    return {"message": "Sistema de Contratación Pública - API"}

# Include router
app.include_router(api_router)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
