from fastapi import FastAPI, APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional
import uuid
from datetime import datetime, timezone, timedelta
import jwt
from passlib.context import CryptContext

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'gestion_contratos')]

# JWT Configuration
SECRET_KEY = os.environ.get('JWT_SECRET', 'super-secret-key-change-in-production')
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Security
security = HTTPBearer()

# Create the main app
app = FastAPI(title="Gestión de Contratos API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# ==================== MODELS ====================

class UserRole:
    ADMIN = "admin"
    USER = "user"

class UserBase(BaseModel):
    email: EmailStr
    nombre: str
    apellido: str

class UserCreate(UserBase):
    password: str
    role: str = UserRole.USER

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str
    email: str
    nombre: str
    apellido: str
    role: str
    created_at: datetime
    is_active: bool = True

class UserInDB(UserBase):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    hashed_password: str
    role: str = UserRole.USER
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    is_active: bool = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

class ContratoBase(BaseModel):
    titulo: str
    descripcion: str
    tipo: str  # laboral, comercial, alquiler, otro
    fecha_inicio: datetime
    fecha_fin: datetime
    monto: Optional[float] = None
    partes: List[str] = []  # Parties involved
    estado: str = "activo"  # activo, vencido, cancelado, pendiente

class ContratoCreate(ContratoBase):
    pass

class ContratoUpdate(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    tipo: Optional[str] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    monto: Optional[float] = None
    partes: Optional[List[str]] = None
    estado: Optional[str] = None

class Contrato(ContratoBase):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_by: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# ==================== HELPER FUNCTIONS ====================

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Token inválido")
        
        user = await db.users.find_one({"id": user_id}, {"_id": 0})
        if user is None:
            raise HTTPException(status_code=401, detail="Usuario no encontrado")
        
        if not user.get("is_active", True):
            raise HTTPException(status_code=401, detail="Usuario desactivado")
            
        return user
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expirado")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token inválido")

async def get_admin_user(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user.get("role") != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Acceso denegado. Se requiere rol de administrador")
    return current_user

# ==================== AUTH ROUTES ====================

# Endpoint para crear el primer admin (solo si no hay usuarios)
@api_router.post("/auth/setup", response_model=Token)
async def setup_first_admin(user_data: UserCreate):
    # Only allow if no users exist
    user_count = await db.users.count_documents({})
    if user_count > 0:
        raise HTTPException(status_code=403, detail="El sistema ya está configurado. Contacte al administrador.")
    
    # Check if email already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    
    # Create first admin
    user_in_db = UserInDB(
        email=user_data.email,
        nombre=user_data.nombre,
        apellido=user_data.apellido,
        hashed_password=get_password_hash(user_data.password),
        role=UserRole.ADMIN
    )
    
    user_dict = user_in_db.model_dump()
    user_dict['created_at'] = user_dict['created_at'].isoformat()
    
    await db.users.insert_one(user_dict)
    
    # Create token
    access_token = create_access_token({"sub": user_in_db.id})
    
    return Token(
        access_token=access_token,
        user=UserResponse(
            id=user_in_db.id,
            email=user_in_db.email,
            nombre=user_in_db.nombre,
            apellido=user_in_db.apellido,
            role=user_in_db.role,
            created_at=user_in_db.created_at,
            is_active=user_in_db.is_active
        )
    )

# Check if system needs setup
@api_router.get("/auth/needs-setup")
async def check_needs_setup():
    user_count = await db.users.count_documents({})
    return {"needs_setup": user_count == 0}

@api_router.post("/auth/login", response_model=Token)
async def login(credentials: UserLogin):
    user = await db.users.find_one({"email": credentials.email}, {"_id": 0})
    
    if not user or not verify_password(credentials.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    
    if not user.get("is_active", True):
        raise HTTPException(status_code=401, detail="Usuario desactivado")
    
    access_token = create_access_token({"sub": user["id"]})
    
    # Parse created_at if it's a string
    created_at = user["created_at"]
    if isinstance(created_at, str):
        created_at = datetime.fromisoformat(created_at)
    
    return Token(
        access_token=access_token,
        user=UserResponse(
            id=user["id"],
            email=user["email"],
            nombre=user["nombre"],
            apellido=user["apellido"],
            role=user["role"],
            created_at=created_at,
            is_active=user.get("is_active", True)
        )
    )

@api_router.get("/auth/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)):
    created_at = current_user["created_at"]
    if isinstance(created_at, str):
        created_at = datetime.fromisoformat(created_at)
    
    return UserResponse(
        id=current_user["id"],
        email=current_user["email"],
        nombre=current_user["nombre"],
        apellido=current_user["apellido"],
        role=current_user["role"],
        created_at=created_at,
        is_active=current_user.get("is_active", True)
    )

# ==================== USER MANAGEMENT (ADMIN ONLY) ====================

@api_router.get("/users", response_model=List[UserResponse])
async def get_all_users(current_user: dict = Depends(get_admin_user)):
    users = await db.users.find({}, {"_id": 0, "hashed_password": 0}).to_list(1000)
    
    result = []
    for user in users:
        created_at = user["created_at"]
        if isinstance(created_at, str):
            created_at = datetime.fromisoformat(created_at)
        
        result.append(UserResponse(
            id=user["id"],
            email=user["email"],
            nombre=user["nombre"],
            apellido=user["apellido"],
            role=user["role"],
            created_at=created_at,
            is_active=user.get("is_active", True)
        ))
    
    return result

@api_router.post("/users", response_model=UserResponse)
async def create_user(user_data: UserCreate, current_user: dict = Depends(get_admin_user)):
    # Check if email already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    
    # Validate role
    if user_data.role not in [UserRole.ADMIN, UserRole.USER]:
        raise HTTPException(status_code=400, detail="Rol inválido")
    
    # Create user
    user_in_db = UserInDB(
        email=user_data.email,
        nombre=user_data.nombre,
        apellido=user_data.apellido,
        hashed_password=get_password_hash(user_data.password),
        role=user_data.role
    )
    
    user_dict = user_in_db.model_dump()
    user_dict['created_at'] = user_dict['created_at'].isoformat()
    
    await db.users.insert_one(user_dict)
    
    return UserResponse(
        id=user_in_db.id,
        email=user_in_db.email,
        nombre=user_in_db.nombre,
        apellido=user_in_db.apellido,
        role=user_in_db.role,
        created_at=user_in_db.created_at,
        is_active=user_in_db.is_active
    )

@api_router.put("/users/{user_id}/role")
async def update_user_role(user_id: str, role: str, current_user: dict = Depends(get_admin_user)):
    if role not in [UserRole.ADMIN, UserRole.USER]:
        raise HTTPException(status_code=400, detail="Rol inválido")
    
    # Can't change own role
    if user_id == current_user["id"]:
        raise HTTPException(status_code=400, detail="No puedes cambiar tu propio rol")
    
    result = await db.users.update_one(
        {"id": user_id},
        {"$set": {"role": role}}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    return {"message": f"Rol actualizado a {role}"}

@api_router.put("/users/{user_id}/toggle-active")
async def toggle_user_active(user_id: str, current_user: dict = Depends(get_admin_user)):
    # Can't deactivate self
    if user_id == current_user["id"]:
        raise HTTPException(status_code=400, detail="No puedes desactivar tu propia cuenta")
    
    user = await db.users.find_one({"id": user_id}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    new_status = not user.get("is_active", True)
    
    await db.users.update_one(
        {"id": user_id},
        {"$set": {"is_active": new_status}}
    )
    
    status_text = "activado" if new_status else "desactivado"
    return {"message": f"Usuario {status_text}", "is_active": new_status}

@api_router.delete("/users/{user_id}")
async def delete_user(user_id: str, current_user: dict = Depends(get_admin_user)):
    # Can't delete self
    if user_id == current_user["id"]:
        raise HTTPException(status_code=400, detail="No puedes eliminar tu propia cuenta")
    
    result = await db.users.delete_one({"id": user_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    return {"message": "Usuario eliminado"}

# ==================== CONTRACT ROUTES ====================

@api_router.post("/contratos", response_model=Contrato)
async def create_contrato(contrato_data: ContratoCreate, current_user: dict = Depends(get_current_user)):
    contrato = Contrato(
        **contrato_data.model_dump(),
        created_by=current_user["id"]
    )
    
    contrato_dict = contrato.model_dump()
    contrato_dict['fecha_inicio'] = contrato_dict['fecha_inicio'].isoformat()
    contrato_dict['fecha_fin'] = contrato_dict['fecha_fin'].isoformat()
    contrato_dict['created_at'] = contrato_dict['created_at'].isoformat()
    contrato_dict['updated_at'] = contrato_dict['updated_at'].isoformat()
    
    await db.contratos.insert_one(contrato_dict)
    
    return contrato

@api_router.get("/contratos", response_model=List[Contrato])
async def get_contratos(
    tipo: Optional[str] = None,
    estado: Optional[str] = None,
    current_user: dict = Depends(get_current_user)
):
    query = {}
    
    # Regular users only see their contracts, admins see all
    if current_user["role"] != UserRole.ADMIN:
        query["created_by"] = current_user["id"]
    
    if tipo:
        query["tipo"] = tipo
    if estado:
        query["estado"] = estado
    
    contratos = await db.contratos.find(query, {"_id": 0}).to_list(1000)
    
    # Convert string dates back to datetime
    for contrato in contratos:
        for field in ['fecha_inicio', 'fecha_fin', 'created_at', 'updated_at']:
            if isinstance(contrato.get(field), str):
                contrato[field] = datetime.fromisoformat(contrato[field])
    
    return contratos

@api_router.get("/contratos/{contrato_id}", response_model=Contrato)
async def get_contrato(contrato_id: str, current_user: dict = Depends(get_current_user)):
    query = {"id": contrato_id}
    
    # Regular users can only access their contracts
    if current_user["role"] != UserRole.ADMIN:
        query["created_by"] = current_user["id"]
    
    contrato = await db.contratos.find_one(query, {"_id": 0})
    
    if not contrato:
        raise HTTPException(status_code=404, detail="Contrato no encontrado")
    
    # Convert string dates
    for field in ['fecha_inicio', 'fecha_fin', 'created_at', 'updated_at']:
        if isinstance(contrato.get(field), str):
            contrato[field] = datetime.fromisoformat(contrato[field])
    
    return contrato

@api_router.put("/contratos/{contrato_id}", response_model=Contrato)
async def update_contrato(
    contrato_id: str,
    contrato_data: ContratoUpdate,
    current_user: dict = Depends(get_current_user)
):
    query = {"id": contrato_id}
    
    # Regular users can only update their contracts
    if current_user["role"] != UserRole.ADMIN:
        query["created_by"] = current_user["id"]
    
    existing = await db.contratos.find_one(query, {"_id": 0})
    if not existing:
        raise HTTPException(status_code=404, detail="Contrato no encontrado")
    
    # Update only provided fields
    update_data = {k: v for k, v in contrato_data.model_dump().items() if v is not None}
    update_data["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    # Convert dates to ISO format
    if "fecha_inicio" in update_data:
        update_data["fecha_inicio"] = update_data["fecha_inicio"].isoformat()
    if "fecha_fin" in update_data:
        update_data["fecha_fin"] = update_data["fecha_fin"].isoformat()
    
    await db.contratos.update_one({"id": contrato_id}, {"$set": update_data})
    
    # Get updated contract
    contrato = await db.contratos.find_one({"id": contrato_id}, {"_id": 0})
    
    # Convert string dates
    for field in ['fecha_inicio', 'fecha_fin', 'created_at', 'updated_at']:
        if isinstance(contrato.get(field), str):
            contrato[field] = datetime.fromisoformat(contrato[field])
    
    return contrato

@api_router.delete("/contratos/{contrato_id}")
async def delete_contrato(contrato_id: str, current_user: dict = Depends(get_current_user)):
    query = {"id": contrato_id}
    
    # Regular users can only delete their contracts
    if current_user["role"] != UserRole.ADMIN:
        query["created_by"] = current_user["id"]
    
    result = await db.contratos.delete_one(query)
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Contrato no encontrado")
    
    return {"message": "Contrato eliminado"}

# ==================== DASHBOARD STATS ====================

@api_router.get("/dashboard/stats")
async def get_dashboard_stats(current_user: dict = Depends(get_current_user)):
    query = {}
    
    # Regular users only see their stats
    if current_user["role"] != UserRole.ADMIN:
        query["created_by"] = current_user["id"]
    
    # Get all contracts for the user
    contratos = await db.contratos.find(query, {"_id": 0}).to_list(1000)
    
    now = datetime.now(timezone.utc)
    
    total = len(contratos)
    activos = 0
    vencidos = 0
    por_vencer = 0  # Contracts expiring in next 30 days
    monto_total = 0
    
    for c in contratos:
        fecha_fin = c.get("fecha_fin")
        if isinstance(fecha_fin, str):
            fecha_fin = datetime.fromisoformat(fecha_fin)
        
        if c.get("estado") == "activo":
            activos += 1
            
            # Check if expiring soon (30 days)
            if fecha_fin:
                days_until_expiry = (fecha_fin - now).days
                if 0 <= days_until_expiry <= 30:
                    por_vencer += 1
        elif c.get("estado") == "vencido":
            vencidos += 1
        
        if c.get("monto"):
            monto_total += c.get("monto", 0)
    
    # Get contracts by type
    por_tipo = {}
    for c in contratos:
        tipo = c.get("tipo", "otro")
        por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
    
    return {
        "total": total,
        "activos": activos,
        "vencidos": vencidos,
        "por_vencer": por_vencer,
        "monto_total": monto_total,
        "por_tipo": por_tipo
    }

# ==================== ROOT ROUTE ====================

@api_router.get("/")
async def root():
    return {"message": "API de Gestión de Contratos"}

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
