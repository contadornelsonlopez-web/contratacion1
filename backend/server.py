from fastapi import FastAPI, APIRouter, HTTPException, Depends, status, UploadFile, File, Form, Header
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, Response
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone
import secrets
import base64
import shutil
import io
import hashlib

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Create uploads directory
UPLOADS_DIR = ROOT_DIR / 'uploads'
UPLOADS_DIR.mkdir(exist_ok=True)

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI(title="Sistema de Contratación Pública")

# Create router with /api prefix
api_router = APIRouter(prefix="/api")

# Password hashing functions
def hash_password(password: str) -> str:
    """Hash password using SHA-256 with salt"""
    salt = "contratacion_publica_salt_2024"
    return hashlib.sha256(f"{password}{salt}".encode()).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    """Verify password against hash"""
    return hash_password(password) == hashed

# Token storage (in-memory for simplicity, tokens are associated with user_id)
active_tokens = {}

async def verify_token(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de autorización requerido"
        )
    
    # Support both "Bearer token" and just "token"
    token = authorization.replace("Bearer ", "") if authorization.startswith("Bearer ") else authorization
    
    # Check if token exists in active tokens
    if token not in active_tokens:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado"
        )
    return token

async def get_current_user(authorization: Optional[str] = Header(None)):
    """Get current user from token"""
    token = await verify_token(authorization)
    user_id = active_tokens.get(token)
    if not user_id:
        raise HTTPException(status_code=401, detail="Token inválido")
    
    user = await db.usuarios.find_one({"id": user_id}, {"_id": 0, "password": 0})
    if not user:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")
    return user

async def require_admin(authorization: Optional[str] = Header(None)):
    """Verify user is admin"""
    user = await get_current_user(authorization)
    if user.get("rol") != "admin":
        raise HTTPException(status_code=403, detail="Acceso denegado. Se requiere rol de administrador")
    return user

# ==================== MODELS ====================

# Vigencia
class Vigencia(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    anio: int
    descripcion: Optional[str] = None
    activa: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class VigenciaCreate(BaseModel):
    anio: int
    descripcion: Optional[str] = None
    activa: bool = True

# Proveedor Persona Natural
class PersonaNatural(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    tipo: str = "natural"
    nombres: str
    apellidos: str
    cedula: str
    direccion: str
    telefono: str
    correo: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PersonaNaturalCreate(BaseModel):
    nombres: str
    apellidos: str
    cedula: str
    direccion: str
    telefono: str
    correo: str

class PersonaNaturalUpdate(BaseModel):
    nombres: Optional[str] = None
    apellidos: Optional[str] = None
    cedula: Optional[str] = None
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None

# Proveedor Persona Jurídica
class PersonaJuridica(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    tipo: str = "juridica"
    razon_social: str
    identificacion: str
    direccion: str
    telefono: str
    correo: str
    representante_legal_nombre: str
    representante_legal_cedula: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PersonaJuridicaCreate(BaseModel):
    razon_social: str
    identificacion: str
    direccion: str
    telefono: str
    correo: str
    representante_legal_nombre: str
    representante_legal_cedula: str

class PersonaJuridicaUpdate(BaseModel):
    razon_social: Optional[str] = None
    identificacion: Optional[str] = None
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    representante_legal_nombre: Optional[str] = None
    representante_legal_cedula: Optional[str] = None

# Entidad
class Entidad(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    nombre: str
    nit: str
    municipio: str
    direccion: str
    telefono: str
    correo: str
    rector_nombre: str
    rector_cedula: str
    logo_entidad: Optional[str] = None  # Base64 or URL
    logo_firma_rector: Optional[str] = None  # Base64 or URL
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class EntidadCreate(BaseModel):
    nombre: str
    nit: str
    municipio: str
    direccion: str
    telefono: str
    correo: str
    rector_nombre: str
    rector_cedula: str
    logo_entidad: Optional[str] = None
    logo_firma_rector: Optional[str] = None

class EntidadUpdate(BaseModel):
    nombre: Optional[str] = None
    nit: Optional[str] = None
    municipio: Optional[str] = None
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    rector_nombre: Optional[str] = None
    rector_cedula: Optional[str] = None
    logo_entidad: Optional[str] = None
    logo_firma_rector: Optional[str] = None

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

# ==================== USER MODELS ====================

class Usuario(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    password: str  # Hashed
    nombre: str
    apellido: str
    rol: str = "usuario"  # "admin" o "usuario"
    activo: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UsuarioCreate(BaseModel):
    email: str
    password: str
    nombre: str
    apellido: str
    rol: str = "usuario"

class UsuarioUpdate(BaseModel):
    email: Optional[str] = None
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    rol: Optional[str] = None
    activo: Optional[bool] = None
    password: Optional[str] = None  # If provided, will be hashed

class UsuarioResponse(BaseModel):
    id: str
    email: str
    nombre: str
    apellido: str
    rol: str
    activo: bool
    created_at: datetime

# ==================== AUTH ENDPOINTS ====================

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    message: str
    token: str
    user: dict

@api_router.post("/auth/login")
async def login(request: LoginRequest):
    # Find user by email
    user = await db.usuarios.find_one({"email": request.username}, {"_id": 0})
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )
    
    # Verify password
    if not verify_password(request.password, user.get("password", "")):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )
    
    # Check if user is active
    if not user.get("activo", True):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario desactivado. Contacte al administrador."
        )
    
    # Generate token
    token = secrets.token_urlsafe(32)
    active_tokens[token] = user["id"]
    
    # Return user info without password
    user_response = {
        "id": user["id"],
        "email": user["email"],
        "nombre": user["nombre"],
        "apellido": user["apellido"],
        "rol": user["rol"],
        "activo": user["activo"]
    }
    
    return {
        "message": "Login exitoso",
        "token": token,
        "user": user_response
    }

@api_router.post("/auth/logout")
async def logout(authorization: Optional[str] = Header(None)):
    """Logout user and invalidate token"""
    if authorization:
        token = authorization.replace("Bearer ", "") if authorization.startswith("Bearer ") else authorization
        if token in active_tokens:
            del active_tokens[token]
    return {"message": "Sesión cerrada exitosamente"}

@api_router.get("/auth/verify")
async def verify_auth(authorization: Optional[str] = Header(None)):
    user = await get_current_user(authorization)
    return {"authenticated": True, "user": user}

@api_router.get("/auth/me")
async def get_me(authorization: Optional[str] = Header(None)):
    """Get current user profile"""
    user = await get_current_user(authorization)
    return user

# ==================== USUARIOS ENDPOINTS (ADMIN ONLY) ====================

@api_router.post("/usuarios", response_model=UsuarioResponse)
async def create_usuario(usuario_data: UsuarioCreate, admin: dict = Depends(require_admin)):
    """Create a new user (admin only)"""
    # Check if email already exists
    existing = await db.usuarios.find_one({"email": usuario_data.email})
    if existing:
        raise HTTPException(status_code=400, detail=f"Ya existe un usuario con el email {usuario_data.email}")
    
    # Create user with hashed password
    usuario = Usuario(
        email=usuario_data.email,
        password=hash_password(usuario_data.password),
        nombre=usuario_data.nombre,
        apellido=usuario_data.apellido,
        rol=usuario_data.rol
    )
    
    doc = usuario.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.usuarios.insert_one(doc)
    
    # Return without password
    return UsuarioResponse(
        id=usuario.id,
        email=usuario.email,
        nombre=usuario.nombre,
        apellido=usuario.apellido,
        rol=usuario.rol,
        activo=usuario.activo,
        created_at=usuario.created_at
    )

@api_router.get("/usuarios", response_model=List[UsuarioResponse])
async def get_usuarios(admin: dict = Depends(require_admin)):
    """Get all users (admin only)"""
    usuarios = await db.usuarios.find({}, {"_id": 0, "password": 0}).to_list(1000)
    return usuarios

@api_router.get("/usuarios/{usuario_id}", response_model=UsuarioResponse)
async def get_usuario(usuario_id: str, admin: dict = Depends(require_admin)):
    """Get a specific user (admin only)"""
    usuario = await db.usuarios.find_one({"id": usuario_id}, {"_id": 0, "password": 0})
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@api_router.put("/usuarios/{usuario_id}", response_model=UsuarioResponse)
async def update_usuario(usuario_id: str, usuario_data: UsuarioUpdate, admin: dict = Depends(require_admin)):
    """Update a user (admin only)"""
    update_data = {k: v for k, v in usuario_data.model_dump().items() if v is not None}
    
    # Hash password if provided
    if 'password' in update_data:
        update_data['password'] = hash_password(update_data['password'])
    
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    result = await db.usuarios.update_one(
        {"id": usuario_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    usuario = await db.usuarios.find_one({"id": usuario_id}, {"_id": 0, "password": 0})
    return usuario

@api_router.delete("/usuarios/{usuario_id}")
async def delete_usuario(usuario_id: str, admin: dict = Depends(require_admin)):
    """Delete a user (admin only)"""
    # Prevent deleting yourself
    if admin["id"] == usuario_id:
        raise HTTPException(status_code=400, detail="No puede eliminar su propia cuenta")
    
    result = await db.usuarios.delete_one({"id": usuario_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Invalidate any active tokens for this user
    tokens_to_remove = [t for t, uid in active_tokens.items() if uid == usuario_id]
    for t in tokens_to_remove:
        del active_tokens[t]
    
    return {"message": "Usuario eliminado exitosamente"}

@api_router.post("/usuarios/init-admin")
async def init_admin_user():
    """Initialize admin user if no users exist"""
    count = await db.usuarios.count_documents({})
    if count > 0:
        return {"message": "Ya existen usuarios en el sistema", "created": False}
    
    # Create default admin user
    admin_user = Usuario(
        email="gerencia@afinsas",
        password=hash_password("98564132"),
        nombre="Administrador",
        apellido="Sistema",
        rol="admin"
    )
    
    doc = admin_user.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.usuarios.insert_one(doc)
    
    return {"message": "Usuario administrador creado exitosamente", "created": True, "email": "gerencia@afinsas"}

# ==================== VIGENCIAS ENDPOINTS ====================

@api_router.post("/vigencias", response_model=Vigencia)
async def create_vigencia(vigencia_data: VigenciaCreate, token: str = Depends(verify_token)):
    # Check if year already exists
    existing = await db.vigencias.find_one({"anio": vigencia_data.anio})
    if existing:
        raise HTTPException(status_code=400, detail=f"La vigencia {vigencia_data.anio} ya existe")
    
    vigencia = Vigencia(**vigencia_data.model_dump())
    doc = vigencia.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.vigencias.insert_one(doc)
    return vigencia

@api_router.get("/vigencias", response_model=List[Vigencia])
async def get_vigencias(token: str = Depends(verify_token)):
    vigencias = await db.vigencias.find({}, {"_id": 0}).sort("anio", 1).to_list(1000)
    for v in vigencias:
        serialize_doc(v)
    return vigencias

@api_router.delete("/vigencias/{vigencia_id}")
async def delete_vigencia(vigencia_id: str, token: str = Depends(verify_token)):
    result = await db.vigencias.delete_one({"id": vigencia_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Vigencia no encontrada")
    return {"message": "Vigencia eliminada exitosamente"}

@api_router.post("/vigencias/inicializar")
async def inicializar_vigencias(token: str = Depends(verify_token)):
    """Crear vigencias del 2020 al 2050"""
    created = 0
    for anio in range(2020, 2051):
        existing = await db.vigencias.find_one({"anio": anio})
        if not existing:
            vigencia = Vigencia(anio=anio, descripcion=f"Vigencia fiscal {anio}")
            doc = vigencia.model_dump()
            doc['created_at'] = doc['created_at'].isoformat()
            await db.vigencias.insert_one(doc)
            created += 1
    return {"message": f"Se crearon {created} vigencias", "total": created}

# ==================== PERSONAS NATURALES ENDPOINTS ====================

@api_router.post("/personas-naturales", response_model=PersonaNatural)
async def create_persona_natural(persona_data: PersonaNaturalCreate, token: str = Depends(verify_token)):
    # Check if cedula already exists
    existing = await db.personas_naturales.find_one({"cedula": persona_data.cedula})
    if existing:
        raise HTTPException(status_code=400, detail=f"Ya existe una persona con la cédula {persona_data.cedula}")
    
    persona = PersonaNatural(**persona_data.model_dump())
    doc = persona.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.personas_naturales.insert_one(doc)
    return persona

@api_router.get("/personas-naturales", response_model=List[PersonaNatural])
async def get_personas_naturales(token: str = Depends(verify_token)):
    personas = await db.personas_naturales.find({}, {"_id": 0}).to_list(1000)
    for p in personas:
        serialize_doc(p)
    return personas

@api_router.get("/personas-naturales/{persona_id}", response_model=PersonaNatural)
async def get_persona_natural(persona_id: str, token: str = Depends(verify_token)):
    persona = await db.personas_naturales.find_one({"id": persona_id}, {"_id": 0})
    if not persona:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    return serialize_doc(persona)

@api_router.put("/personas-naturales/{persona_id}", response_model=PersonaNatural)
async def update_persona_natural(persona_id: str, persona_data: PersonaNaturalUpdate, token: str = Depends(verify_token)):
    update_data = {k: v for k, v in persona_data.model_dump().items() if v is not None}
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    result = await db.personas_naturales.update_one(
        {"id": persona_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    
    persona = await db.personas_naturales.find_one({"id": persona_id}, {"_id": 0})
    return serialize_doc(persona)

@api_router.delete("/personas-naturales/{persona_id}")
async def delete_persona_natural(persona_id: str, token: str = Depends(verify_token)):
    result = await db.personas_naturales.delete_one({"id": persona_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    return {"message": "Persona natural eliminada exitosamente"}

# ==================== PERSONAS JURÍDICAS ENDPOINTS ====================

@api_router.post("/personas-juridicas", response_model=PersonaJuridica)
async def create_persona_juridica(persona_data: PersonaJuridicaCreate, token: str = Depends(verify_token)):
    # Check if identificacion already exists
    existing = await db.personas_juridicas.find_one({"identificacion": persona_data.identificacion})
    if existing:
        raise HTTPException(status_code=400, detail=f"Ya existe una empresa con la identificación {persona_data.identificacion}")
    
    persona = PersonaJuridica(**persona_data.model_dump())
    doc = persona.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.personas_juridicas.insert_one(doc)
    return persona

@api_router.get("/personas-juridicas", response_model=List[PersonaJuridica])
async def get_personas_juridicas(token: str = Depends(verify_token)):
    personas = await db.personas_juridicas.find({}, {"_id": 0}).to_list(1000)
    for p in personas:
        serialize_doc(p)
    return personas

@api_router.get("/personas-juridicas/{persona_id}", response_model=PersonaJuridica)
async def get_persona_juridica(persona_id: str, token: str = Depends(verify_token)):
    persona = await db.personas_juridicas.find_one({"id": persona_id}, {"_id": 0})
    if not persona:
        raise HTTPException(status_code=404, detail="Persona jurídica no encontrada")
    return serialize_doc(persona)

@api_router.put("/personas-juridicas/{persona_id}", response_model=PersonaJuridica)
async def update_persona_juridica(persona_id: str, persona_data: PersonaJuridicaUpdate, token: str = Depends(verify_token)):
    update_data = {k: v for k, v in persona_data.model_dump().items() if v is not None}
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    result = await db.personas_juridicas.update_one(
        {"id": persona_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Persona jurídica no encontrada")
    
    persona = await db.personas_juridicas.find_one({"id": persona_id}, {"_id": 0})
    return serialize_doc(persona)

@api_router.delete("/personas-juridicas/{persona_id}")
async def delete_persona_juridica(persona_id: str, token: str = Depends(verify_token)):
    result = await db.personas_juridicas.delete_one({"id": persona_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Persona jurídica no encontrada")
    return {"message": "Persona jurídica eliminada exitosamente"}

# ==================== ENTIDADES ENDPOINTS ====================

@api_router.post("/entidades", response_model=Entidad)
async def create_entidad(entidad_data: EntidadCreate, token: str = Depends(verify_token)):
    # Check if NIT already exists
    existing = await db.entidades.find_one({"nit": entidad_data.nit})
    if existing:
        raise HTTPException(status_code=400, detail=f"Ya existe una entidad con el NIT {entidad_data.nit}")
    
    entidad = Entidad(**entidad_data.model_dump())
    doc = entidad.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    await db.entidades.insert_one(doc)
    return entidad

@api_router.get("/entidades", response_model=List[Entidad])
async def get_entidades(token: str = Depends(verify_token)):
    entidades = await db.entidades.find({}, {"_id": 0}).to_list(1000)
    for e in entidades:
        serialize_doc(e)
    return entidades

@api_router.get("/entidades/{entidad_id}", response_model=Entidad)
async def get_entidad(entidad_id: str, token: str = Depends(verify_token)):
    entidad = await db.entidades.find_one({"id": entidad_id}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    return serialize_doc(entidad)

@api_router.put("/entidades/{entidad_id}", response_model=Entidad)
async def update_entidad(entidad_id: str, entidad_data: EntidadUpdate, token: str = Depends(verify_token)):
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
async def delete_entidad(entidad_id: str, token: str = Depends(verify_token)):
    result = await db.entidades.delete_one({"id": entidad_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    return {"message": "Entidad eliminada exitosamente"}

# ==================== IMPORTACIÓN MASIVA DESDE EXCEL ====================

@api_router.post("/import/personas-naturales")
async def import_personas_naturales(file: UploadFile = File(...), token: str = Depends(verify_token)):
    """
    Importa personas naturales desde un archivo Excel.
    Columnas requeridas: cedula, nombres, apellidos, direccion, telefono, correo
    """
    import pandas as pd
    
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="El archivo debe ser Excel (.xlsx o .xls)")
    
    try:
        contents = await file.read()
        df = pd.read_excel(io.BytesIO(contents))
        
        # Normalizar nombres de columnas (lowercase y sin espacios)
        df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
        
        required_columns = ['cedula', 'nombres', 'apellidos']
        missing = [col for col in required_columns if col not in df.columns]
        if missing:
            raise HTTPException(status_code=400, detail=f"Columnas faltantes: {', '.join(missing)}")
        
        imported = 0
        skipped = 0
        errors = []
        
        for idx, row in df.iterrows():
            try:
                cedula = str(row['cedula']).strip()
                if not cedula or cedula == 'nan':
                    skipped += 1
                    continue
                
                # Verificar si ya existe
                existing = await db.personas_naturales.find_one({"cedula": cedula})
                if existing:
                    skipped += 1
                    continue
                
                doc = {
                    "id": str(uuid.uuid4()),
                    "tipo": "natural",
                    "cedula": cedula,
                    "nombres": str(row.get('nombres', '')).strip(),
                    "apellidos": str(row.get('apellidos', '')).strip(),
                    "direccion": str(row.get('direccion', '')).strip() if pd.notna(row.get('direccion')) else '',
                    "telefono": str(row.get('telefono', '')).strip() if pd.notna(row.get('telefono')) else '',
                    "correo": str(row.get('correo', '')).strip() if pd.notna(row.get('correo')) else '',
                    "created_at": datetime.now(timezone.utc).isoformat(),
                    "updated_at": datetime.now(timezone.utc).isoformat()
                }
                
                await db.personas_naturales.insert_one(doc)
                imported += 1
                
            except Exception as e:
                errors.append(f"Fila {idx + 2}: {str(e)}")
        
        return {
            "message": f"Importación completada",
            "imported": imported,
            "skipped": skipped,
            "errors": errors[:10]  # Mostrar solo los primeros 10 errores
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error procesando archivo: {str(e)}")

@api_router.post("/import/personas-juridicas")
async def import_personas_juridicas(file: UploadFile = File(...), token: str = Depends(verify_token)):
    """
    Importa personas jurídicas desde un archivo Excel.
    Columnas requeridas: identificacion (NIT), razon_social, representante_legal_nombre, representante_legal_cedula
    Columnas opcionales: direccion, telefono, correo
    """
    import pandas as pd
    
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="El archivo debe ser Excel (.xlsx o .xls)")
    
    try:
        contents = await file.read()
        df = pd.read_excel(io.BytesIO(contents))
        
        # Normalizar nombres de columnas
        df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
        
        # Mapear nombres alternativos de columnas
        column_mapping = {
            'nit': 'identificacion',
            'nombre': 'razon_social',
            'empresa': 'razon_social',
            'rep_legal': 'representante_legal_nombre',
            'cedula_rep': 'representante_legal_cedula'
        }
        df.rename(columns=column_mapping, inplace=True)
        
        required_columns = ['identificacion', 'razon_social']
        missing = [col for col in required_columns if col not in df.columns]
        if missing:
            raise HTTPException(status_code=400, detail=f"Columnas faltantes: {', '.join(missing)}. Use 'nit' o 'identificacion' para el NIT.")
        
        imported = 0
        skipped = 0
        errors = []
        
        for idx, row in df.iterrows():
            try:
                identificacion = str(row['identificacion']).strip()
                if not identificacion or identificacion == 'nan':
                    skipped += 1
                    continue
                
                # Verificar si ya existe
                existing = await db.personas_juridicas.find_one({"identificacion": identificacion})
                if existing:
                    skipped += 1
                    continue
                
                doc = {
                    "id": str(uuid.uuid4()),
                    "tipo": "juridica",
                    "identificacion": identificacion,
                    "razon_social": str(row.get('razon_social', '')).strip(),
                    "representante_legal_nombre": str(row.get('representante_legal_nombre', '')).strip() if pd.notna(row.get('representante_legal_nombre')) else '',
                    "representante_legal_cedula": str(row.get('representante_legal_cedula', '')).strip() if pd.notna(row.get('representante_legal_cedula')) else '',
                    "direccion": str(row.get('direccion', '')).strip() if pd.notna(row.get('direccion')) else '',
                    "telefono": str(row.get('telefono', '')).strip() if pd.notna(row.get('telefono')) else '',
                    "correo": str(row.get('correo', '')).strip() if pd.notna(row.get('correo')) else '',
                    "created_at": datetime.now(timezone.utc).isoformat(),
                    "updated_at": datetime.now(timezone.utc).isoformat()
                }
                
                await db.personas_juridicas.insert_one(doc)
                imported += 1
                
            except Exception as e:
                errors.append(f"Fila {idx + 2}: {str(e)}")
        
        return {
            "message": f"Importación completada",
            "imported": imported,
            "skipped": skipped,
            "errors": errors[:10]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error procesando archivo: {str(e)}")

@api_router.post("/import/entidades")
async def import_entidades(file: UploadFile = File(...), token: str = Depends(verify_token)):
    """
    Importa entidades desde un archivo Excel.
    Columnas requeridas: nit, nombre, municipio, rector_nombre, rector_cedula
    Columnas opcionales: direccion, telefono, correo
    """
    import pandas as pd
    
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="El archivo debe ser Excel (.xlsx o .xls)")
    
    try:
        contents = await file.read()
        df = pd.read_excel(io.BytesIO(contents))
        
        # Normalizar nombres de columnas
        df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
        
        required_columns = ['nit', 'nombre', 'municipio']
        missing = [col for col in required_columns if col not in df.columns]
        if missing:
            raise HTTPException(status_code=400, detail=f"Columnas faltantes: {', '.join(missing)}")
        
        imported = 0
        skipped = 0
        errors = []
        
        for idx, row in df.iterrows():
            try:
                nit = str(row['nit']).strip()
                if not nit or nit == 'nan':
                    skipped += 1
                    continue
                
                # Verificar si ya existe
                existing = await db.entidades.find_one({"nit": nit})
                if existing:
                    skipped += 1
                    continue
                
                doc = {
                    "id": str(uuid.uuid4()),
                    "nit": nit,
                    "nombre": str(row.get('nombre', '')).strip(),
                    "municipio": str(row.get('municipio', '')).strip(),
                    "direccion": str(row.get('direccion', '')).strip() if pd.notna(row.get('direccion')) else '',
                    "telefono": str(row.get('telefono', '')).strip() if pd.notna(row.get('telefono')) else '',
                    "correo": str(row.get('correo', '')).strip() if pd.notna(row.get('correo')) else '',
                    "rector_nombre": str(row.get('rector_nombre', '')).strip() if pd.notna(row.get('rector_nombre')) else '',
                    "rector_cedula": str(row.get('rector_cedula', '')).strip() if pd.notna(row.get('rector_cedula')) else '',
                    "logo_entidad": None,
                    "logo_firma_rector": None,
                    "created_at": datetime.now(timezone.utc).isoformat(),
                    "updated_at": datetime.now(timezone.utc).isoformat()
                }
                
                await db.entidades.insert_one(doc)
                imported += 1
                
            except Exception as e:
                errors.append(f"Fila {idx + 2}: {str(e)}")
        
        return {
            "message": f"Importación completada",
            "imported": imported,
            "skipped": skipped,
            "errors": errors[:10]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error procesando archivo: {str(e)}")

@api_router.get("/import/plantilla/{tipo}")
async def download_plantilla(tipo: str, token: str = Depends(verify_token)):
    """
    Descarga una plantilla Excel de ejemplo para importación.
    Tipos: personas-naturales, personas-juridicas, entidades
    """
    import pandas as pd
    
    if tipo == "personas-naturales":
        data = {
            "cedula": ["1234567890", "0987654321"],
            "nombres": ["Juan Carlos", "María Elena"],
            "apellidos": ["Pérez García", "López Rodríguez"],
            "direccion": ["Calle 100 #15-20", "Carrera 50 #30-40"],
            "telefono": ["3001234567", "3109876543"],
            "correo": ["juan@email.com", "maria@email.com"]
        }
        filename = "plantilla_personas_naturales.xlsx"
    elif tipo == "personas-juridicas":
        data = {
            "identificacion": ["900123456-1", "800987654-2"],
            "razon_social": ["Empresa ABC S.A.S", "Comercializadora XYZ Ltda"],
            "representante_legal_nombre": ["Pedro Gómez", "Ana Torres"],
            "representante_legal_cedula": ["12345678", "87654321"],
            "direccion": ["Av. Principal #10-20", "Calle 5 #25-30"],
            "telefono": ["6011234567", "6029876543"],
            "correo": ["contacto@abc.com", "info@xyz.com"]
        }
        filename = "plantilla_personas_juridicas.xlsx"
    elif tipo == "entidades":
        data = {
            "nit": ["900111222-3", "800333444-5"],
            "nombre": ["Institución Educativa San José", "Colegio María Auxiliadora"],
            "municipio": ["Bogotá", "Medellín"],
            "direccion": ["Calle 10 #5-30", "Carrera 20 #15-40"],
            "telefono": ["6011111111", "6042222222"],
            "correo": ["ie.sanjose@edu.co", "col.maria@edu.co"],
            "rector_nombre": ["Carlos Martínez", "Laura Sánchez"],
            "rector_cedula": ["11111111", "22222222"]
        }
        filename = "plantilla_entidades.xlsx"
    else:
        raise HTTPException(status_code=400, detail="Tipo no válido. Use: personas-naturales, personas-juridicas, entidades")
    
    df = pd.DataFrame(data)
    
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Datos')
    output.seek(0)
    
    return Response(
        content=output.getvalue(),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'}
    )

# ==================== DASHBOARD STATS ====================

@api_router.get("/dashboard/stats")
async def get_dashboard_stats(token: str = Depends(verify_token)):
    vigencias_count = await db.vigencias.count_documents({})
    personas_naturales_count = await db.personas_naturales.count_documents({})
    personas_juridicas_count = await db.personas_juridicas.count_documents({})
    entidades_count = await db.entidades.count_documents({})
    procesos_count = await db.procesos.count_documents({})
    
    return {
        "vigencias": vigencias_count,
        "personas_naturales": personas_naturales_count,
        "personas_juridicas": personas_juridicas_count,
        "entidades": entidades_count,
        "proveedores_total": personas_naturales_count + personas_juridicas_count,
        "procesos": procesos_count
    }

# ==================== PROCESOS DE CONTRATACIÓN ====================

# Modelo de Item de Cotización
class ItemCotizacion(BaseModel):
    descripcion: str
    cantidad: int
    unidad: str
    valor_unitario: float
    valor_total: float

# Modelo de Oferta/Propuesta para Evaluación
class OfertaEvaluacion(BaseModel):
    proveedor_id: str
    proveedor_tipo: str  # "natural" o "juridica"
    proveedor_documento: str
    proveedor_nombre: str
    valor_ofertado: float = 0
    calificacion: float = 0  # Porcentaje de 0 a 100
    observaciones: Optional[str] = None
    cumple_requisitos: bool = True

# Modelo de Proceso
class ProcesoContratacion(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    numero_proceso: str = ""
    vigencia: str
    entidad_id: str
    objeto_contrato: str
    tipo_contrato: str = "Suministro"
    valor_presupuestado: float
    cdp_numero: str
    rcp_numero: Optional[str] = None
    plazo_dias: int
    fecha_apertura: str
    fecha_cierre: str
    fecha_adjudicacion: Optional[str] = None
    fecha_inicio_contrato: Optional[str] = None
    fecha_fin_contrato: Optional[str] = None
    estado: str = "borrador"
    proveedor_adjudicado_id: Optional[str] = None
    proveedor_adjudicado_tipo: Optional[str] = None  # "natural" o "juridica"
    items: List[ItemCotizacion] = []
    imagen_cotizacion: Optional[str] = None  # Base64 o URL de imagen de cotización
    ofertas: List[OfertaEvaluacion] = []  # Ofertas recibidas para evaluación
    rubro_presupuestal: str = "2.1.2.02.02.008 Otros bienes transportables"
    fuente_recursos: str = "Gratuidad"
    evaluador_nombre: Optional[str] = None
    evaluador_cedula: Optional[str] = None
    interventor_nombre: Optional[str] = None
    interventor_cedula: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ProcesoCreate(BaseModel):
    vigencia: str
    entidad_id: str
    objeto_contrato: str
    tipo_contrato: str = "Suministro"
    valor_presupuestado: float
    cdp_numero: str
    plazo_dias: int
    fecha_apertura: str
    fecha_cierre: str
    items: List[ItemCotizacion] = []
    imagen_cotizacion: Optional[str] = None
    rubro_presupuestal: str = "2.1.2.02.02.008 Otros bienes transportables"
    fuente_recursos: str = "Gratuidad"

class ProcesoUpdate(BaseModel):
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
    proveedor_adjudicado_tipo: Optional[str] = None
    items: Optional[List[ItemCotizacion]] = None
    imagen_cotizacion: Optional[str] = None
    ofertas: Optional[List[OfertaEvaluacion]] = None
    rubro_presupuestal: Optional[str] = None
    fuente_recursos: Optional[str] = None
    evaluador_nombre: Optional[str] = None
    evaluador_cedula: Optional[str] = None
    interventor_nombre: Optional[str] = None
    interventor_cedula: Optional[str] = None

# ==================== BUSCAR PROVEEDOR POR DOCUMENTO ====================

@api_router.get("/proveedores/buscar/{documento}")
async def buscar_proveedor_por_documento(documento: str, token: str = Depends(verify_token)):
    """Busca un proveedor (natural o jurídico) por su documento/NIT"""
    # Limpiar documento (solo números)
    doc_limpio = ''.join(filter(str.isdigit, documento))
    
    # Buscar en personas naturales por cédula
    persona_natural = await db.personas_naturales.find_one(
        {"cedula": {"$regex": doc_limpio}}, 
        {"_id": 0}
    )
    if persona_natural:
        return {
            "encontrado": True,
            "tipo": "natural",
            "id": persona_natural["id"],
            "documento": persona_natural["cedula"],
            "nombre": f"{persona_natural['nombres']} {persona_natural['apellidos']}"
        }
    
    # Buscar en personas jurídicas - primero por documento original (con guión)
    persona_juridica = await db.personas_juridicas.find_one(
        {"identificacion": documento}, 
        {"_id": 0}
    )
    
    # Si no encuentra, buscar por número sin guión
    if not persona_juridica:
        # Buscar documentos que contengan los dígitos
        personas_juridicas = await db.personas_juridicas.find({}, {"_id": 0}).to_list(1000)
        for pj in personas_juridicas:
            nit_limpio = ''.join(filter(str.isdigit, pj.get('identificacion', '')))
            if nit_limpio == doc_limpio or doc_limpio in nit_limpio:
                persona_juridica = pj
                break
    
    if persona_juridica:
        return {
            "encontrado": True,
            "tipo": "juridica",
            "id": persona_juridica["id"],
            "documento": persona_juridica["identificacion"],
            "nombre": persona_juridica["razon_social"]
        }
    
    return {"encontrado": False, "mensaje": "Proveedor no encontrado"}

async def generar_numero_proceso(entidad_id: str, vigencia: str) -> str:
    """Genera número de proceso como: VIGENCIA-CONSECUTIVO-NIT"""
    entidad = await db.entidades.find_one({"id": entidad_id}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    
    count = await db.procesos.count_documents({"vigencia": vigencia, "entidad_id": entidad_id})
    consecutivo = str(count + 1).zfill(3)
    nit_limpio = entidad['nit'].replace('.', '').replace('-', '')[:9]
    
    return f"{vigencia}-{consecutivo}-{nit_limpio}"

@api_router.post("/procesos", response_model=ProcesoContratacion)
async def create_proceso(proceso_data: ProcesoCreate, token: str = Depends(verify_token)):
    numero_proceso = await generar_numero_proceso(proceso_data.entidad_id, proceso_data.vigencia)
    
    proceso = ProcesoContratacion(
        numero_proceso=numero_proceso,
        **proceso_data.model_dump()
    )
    doc = proceso.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    # Convert items to dict
    doc['items'] = [item.model_dump() if hasattr(item, 'model_dump') else item for item in doc['items']]
    
    await db.procesos.insert_one(doc)
    return proceso

@api_router.get("/procesos")
async def get_procesos(vigencia: Optional[str] = None, entidad_id: Optional[str] = None, token: str = Depends(verify_token)):
    query = {}
    if vigencia:
        query["vigencia"] = vigencia
    if entidad_id:
        query["entidad_id"] = entidad_id
    
    procesos = await db.procesos.find(query, {"_id": 0}).sort("created_at", -1).to_list(1000)
    for p in procesos:
        serialize_doc(p)
    return procesos

@api_router.get("/procesos/{proceso_id}")
async def get_proceso(proceso_id: str, token: str = Depends(verify_token)):
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    return serialize_doc(proceso)

@api_router.put("/procesos/{proceso_id}")
async def update_proceso(proceso_id: str, proceso_data: ProcesoUpdate, token: str = Depends(verify_token)):
    update_data = {k: v for k, v in proceso_data.model_dump().items() if v is not None}
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    # Convert items if present
    if 'items' in update_data and update_data['items']:
        update_data['items'] = [item.model_dump() if hasattr(item, 'model_dump') else item for item in update_data['items']]
    
    # Convert ofertas if present
    if 'ofertas' in update_data and update_data['ofertas']:
        update_data['ofertas'] = [oferta.model_dump() if hasattr(oferta, 'model_dump') else oferta for oferta in update_data['ofertas']]
    
    result = await db.procesos.update_one(
        {"id": proceso_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    return serialize_doc(proceso)

@api_router.delete("/procesos/{proceso_id}")
async def delete_proceso(proceso_id: str, token: str = Depends(verify_token)):
    result = await db.procesos.delete_one({"id": proceso_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    return {"message": "Proceso eliminado exitosamente"}

# ==================== FORMATOS ====================
from formatos import FORMATOS_LISTA, generar_formato
from plantillas_html import generar_html_formato

@api_router.get("/formatos")
async def get_lista_formatos(token: str = Depends(verify_token)):
    """Obtiene la lista de los 24 formatos disponibles"""
    return FORMATOS_LISTA

@api_router.get("/procesos/{proceso_id}/formatos")
async def get_formatos_proceso(proceso_id: str, token: str = Depends(verify_token)):
    """Obtiene información de todos los formatos disponibles para un proceso"""
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    # Todos los 24 formatos están disponibles para edición/visualización
    formatos_disponibles = []
    for f in FORMATOS_LISTA:
        formatos_disponibles.append({
            **f,
            "disponible": True  # Todos los formatos siempre disponibles
        })
    
    return {
        "proceso": proceso,
        "formatos": formatos_disponibles
    }

@api_router.get("/procesos/{proceso_id}/formato/{formato_id}")
async def get_formato_detalle(proceso_id: str, formato_id: int, token: str = Depends(verify_token)):
    """Genera el contenido de un formato específico para un proceso"""
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    entidad = await db.entidades.find_one({"id": proceso['entidad_id']}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    
    # Obtener proveedor adjudicado si existe
    proveedor = None
    if proceso.get('proveedor_adjudicado_id'):
        tipo = proceso.get('proveedor_adjudicado_tipo', 'natural')
        if tipo == 'natural':
            proveedor = await db.personas_naturales.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
        else:
            proveedor = await db.personas_juridicas.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
    
    items = proceso.get('items', [])
    
    formato = generar_formato(formato_id, proceso, entidad, proveedor, items)
    
    return formato

@api_router.get("/procesos/{proceso_id}/formato/{formato_id}/html", response_class=HTMLResponse)
async def get_formato_html(proceso_id: str, formato_id: int, token: str = Depends(verify_token)):
    """Genera el HTML renderizado de un formato específico para un proceso"""
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    entidad = await db.entidades.find_one({"id": proceso['entidad_id']}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    
    # Obtener proveedor adjudicado si existe
    proveedor = None
    if proceso.get('proveedor_adjudicado_id'):
        tipo = proceso.get('proveedor_adjudicado_tipo', 'natural')
        if tipo == 'natural':
            proveedor = await db.personas_naturales.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
        else:
            proveedor = await db.personas_juridicas.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
    
    items = proceso.get('items', [])
    
    # Buscar plantilla personalizada en BD
    plantilla_db = await db.plantillas.find_one({"formato_id": formato_id}, {"_id": 0})
    
    if plantilla_db:
        # Usar plantilla personalizada - reemplazar variables
        html_content = plantilla_db["html"]
        # Aquí podrías implementar un sistema de reemplazo de variables más sofisticado
    else:
        # Usar plantilla por defecto
        html_content = generar_html_formato(formato_id, proceso, entidad, proveedor, items)
    
    return HTMLResponse(content=html_content)

@api_router.get("/procesos/{proceso_id}/formato/{formato_id}/pdf")
async def get_formato_pdf(proceso_id: str, formato_id: int, token: str = Depends(verify_token)):
    """Genera el PDF de un formato específico para un proceso"""
    proceso = await db.procesos.find_one({"id": proceso_id}, {"_id": 0})
    if not proceso:
        raise HTTPException(status_code=404, detail="Proceso no encontrado")
    
    entidad = await db.entidades.find_one({"id": proceso['entidad_id']}, {"_id": 0})
    if not entidad:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    
    # Obtener proveedor adjudicado si existe
    proveedor = None
    if proceso.get('proveedor_adjudicado_id'):
        tipo = proceso.get('proveedor_adjudicado_tipo', 'natural')
        if tipo == 'natural':
            proveedor = await db.personas_naturales.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
        else:
            proveedor = await db.personas_juridicas.find_one({"id": proceso['proveedor_adjudicado_id']}, {"_id": 0})
    
    items = proceso.get('items', [])
    
    # Generar HTML
    html_content = generar_html_formato(formato_id, proceso, entidad, proveedor, items)
    
    # Convertir a PDF usando WeasyPrint
    try:
        from weasyprint import HTML
        pdf_bytes = HTML(string=html_content).write_pdf()
        
        # Obtener nombre del formato
        formato_info = next((f for f in FORMATOS_LISTA if f['id'] == formato_id), None)
        nombre_formato = formato_info['codigo'] if formato_info else f"formato_{formato_id}"
        filename = f"{nombre_formato}_{proceso.get('numero_proceso', 'proceso')}.pdf"
        
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f'attachment; filename="{filename}"'
            }
        )
    except Exception as e:
        logger.error(f"Error generando PDF: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error generando PDF: {str(e)}")

# ==================== EDITOR DE PLANTILLAS ====================

# Lista de variables disponibles para cada formato
VARIABLES_PLANTILLAS = {
    "entidad": ["nombre", "nit", "municipio", "direccion", "telefono", "correo", "rector_nombre", "rector_cedula", "logo_entidad", "logo_firma_rector"],
    "proceso": ["numero_proceso", "objeto_contrato", "valor_presupuestado", "plazo_dias", "fecha_apertura", "fecha_cierre", "fecha_adjudicacion", "fecha_inicio_contrato", "fecha_fin_contrato", "cdp_numero", "rubro_presupuestal", "fuente_recursos", "vigencia", "tipo_contrato", "estado"],
    "proveedor": ["nombres", "apellidos", "cedula", "razon_social", "identificacion", "representante_legal_nombre", "representante_legal_cedula", "direccion", "telefono", "correo"],
    "items": ["descripcion", "cantidad", "unidad", "valor_unitario", "valor_total"]
}

@api_router.get("/plantillas")
async def get_plantillas_lista(token: str = Depends(verify_token)):
    """Obtiene la lista de plantillas con su estado (personalizada o por defecto)"""
    plantillas_db = await db.plantillas.find({}, {"_id": 0}).to_list(100)
    plantillas_ids = {p['formato_id'] for p in plantillas_db}
    
    resultado = []
    for formato in FORMATOS_LISTA:
        resultado.append({
            "id": formato["id"],
            "codigo": formato["codigo"],
            "nombre": formato["nombre"],
            "personalizada": formato["id"] in plantillas_ids
        })
    
    return resultado

@api_router.get("/plantillas/variables")
async def get_variables_disponibles(token: str = Depends(verify_token)):
    """Obtiene la lista de variables disponibles para usar en plantillas"""
    return VARIABLES_PLANTILLAS

@api_router.get("/plantillas/{formato_id}")
async def get_plantilla(formato_id: int, token: str = Depends(verify_token)):
    """Obtiene el HTML de una plantilla específica"""
    from plantillas_html import PLANTILLAS, CSS_ESTILOS
    
    # Verificar que el formato existe
    if formato_id < 1 or formato_id > 24:
        raise HTTPException(status_code=404, detail="Formato no encontrado")
    
    # Buscar en BD primero
    plantilla_db = await db.plantillas.find_one({"formato_id": formato_id}, {"_id": 0})
    
    if plantilla_db:
        return {
            "formato_id": formato_id,
            "html": plantilla_db["html"],
            "css": plantilla_db.get("css", CSS_ESTILOS),
            "personalizada": True,
            "updated_at": plantilla_db.get("updated_at")
        }
    
    # Si no existe en BD, generar plantilla por defecto con datos de ejemplo
    plantilla_fn = PLANTILLAS.get(formato_id)
    if not plantilla_fn:
        raise HTTPException(status_code=404, detail="Plantilla no encontrada")
    
    # Datos de ejemplo para mostrar la plantilla
    proceso_ejemplo = {
        "numero_proceso": "{{numero_proceso}}",
        "objeto_contrato": "{{objeto_contrato}}",
        "valor_presupuestado": 1000000,
        "plazo_dias": 30,
        "fecha_apertura": "2025-01-15",
        "fecha_cierre": "2025-01-20",
        "cdp_numero": "{{cdp_numero}}",
        "rubro_presupuestal": "{{rubro_presupuestal}}",
        "fuente_recursos": "{{fuente_recursos}}",
        "vigencia": "2025",
        "tipo_contrato": "Suministro",
        "estado": "Borrador"
    }
    entidad_ejemplo = {
        "nombre": "{{entidad.nombre}}",
        "nit": "{{entidad.nit}}",
        "municipio": "{{entidad.municipio}}",
        "direccion": "{{entidad.direccion}}",
        "telefono": "{{entidad.telefono}}",
        "correo": "{{entidad.correo}}",
        "rector_nombre": "{{entidad.rector_nombre}}",
        "rector_cedula": "{{entidad.rector_cedula}}"
    }
    
    html_generado = plantilla_fn(proceso_ejemplo, entidad_ejemplo, {}, [])
    
    return {
        "formato_id": formato_id,
        "html": html_generado,
        "css": CSS_ESTILOS,
        "personalizada": False,
        "updated_at": None
    }

@api_router.put("/plantillas/{formato_id}")
async def guardar_plantilla(formato_id: int, data: dict, token: str = Depends(verify_token)):
    """Guarda una plantilla personalizada"""
    if formato_id < 1 or formato_id > 24:
        raise HTTPException(status_code=404, detail="Formato no encontrado")
    
    html_content = data.get("html", "")
    css_content = data.get("css", "")
    
    if not html_content:
        raise HTTPException(status_code=400, detail="El HTML no puede estar vacío")
    
    plantilla_data = {
        "formato_id": formato_id,
        "html": html_content,
        "css": css_content,
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    
    # Upsert: actualizar si existe, crear si no
    await db.plantillas.update_one(
        {"formato_id": formato_id},
        {"$set": plantilla_data},
        upsert=True
    )
    
    return {"message": "Plantilla guardada exitosamente", "formato_id": formato_id}

@api_router.delete("/plantillas/{formato_id}")
async def restaurar_plantilla(formato_id: int, token: str = Depends(verify_token)):
    """Restaura una plantilla a su versión por defecto (elimina la personalizada)"""
    if formato_id < 1 or formato_id > 24:
        raise HTTPException(status_code=404, detail="Formato no encontrado")
    
    result = await db.plantillas.delete_one({"formato_id": formato_id})
    
    if result.deleted_count == 0:
        return {"message": "La plantilla ya usa la versión por defecto"}
    
    return {"message": "Plantilla restaurada a la versión por defecto"}

@api_router.post("/plantillas/{formato_id}/preview")
async def preview_plantilla(formato_id: int, data: dict, token: str = Depends(verify_token)):
    """Genera una vista previa de la plantilla con datos de ejemplo"""
    html_content = data.get("html", "")
    
    if not html_content:
        raise HTTPException(status_code=400, detail="El HTML no puede estar vacío")
    
    return HTMLResponse(content=html_content)

# ==================== ROOT ENDPOINT ====================

@api_router.get("/")
async def root():
    return {"message": "Sistema de Contratación Pública - API"}

# Include router
app.include_router(api_router)

# Mount static files for uploads
app.mount("/uploads", StaticFiles(directory=str(UPLOADS_DIR)), name="uploads")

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

@app.on_event("startup")
async def startup_event():
    """Initialize admin user on startup if no users exist"""
    try:
        count = await db.usuarios.count_documents({})
        if count == 0:
            admin_user = Usuario(
                email="gerencia@afinsas",
                password=hash_password("98564132"),
                nombre="Administrador",
                apellido="Sistema",
                rol="admin"
            )
            doc = admin_user.model_dump()
            doc['created_at'] = doc['created_at'].isoformat()
            doc['updated_at'] = doc['updated_at'].isoformat()
            await db.usuarios.insert_one(doc)
            logger.info("Usuario administrador creado: gerencia@afinsas")
        else:
            logger.info(f"Sistema iniciado con {count} usuarios existentes")
    except Exception as e:
        logger.error(f"Error al inicializar usuario admin: {e}")

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
