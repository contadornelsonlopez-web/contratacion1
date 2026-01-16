import { useState, useEffect, createContext, useContext } from "react";
import "@/App.css";
import axios from "axios";
import { Toaster, toast } from "sonner";
import {
  Building2,
  Users,
  Calendar,
  LogOut,
  Plus,
  Edit,
  Trash2,
  Search,
  Menu,
  X,
  Briefcase,
  User,
  Upload,
  Image,
  LayoutDashboard,
  FileText,
  Eye,
  Download,
  ChevronRight,
  CheckCircle,
  Clock,
  AlertCircle,
  Play,
  Flag,
  FileCheck,
  Settings,
  Code,
  RotateCcw,
  Save,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger, DialogFooter } from "@/components/ui/dialog";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Separator } from "@/components/ui/separator";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Textarea } from "@/components/ui/textarea";
import { ScrollArea } from "@/components/ui/scroll-area";
import Editor from "@monaco-editor/react";

// Use relative URLs for API calls (works when frontend and backend share same domain)
// This avoids Mixed Content issues in the Emergent preview environment
const API_BASE = '/api';

// Logo de AFINSAS
const LOGO_AFINSAS = "https://customer-assets.emergentagent.com/job_vendor-setup-1/artifacts/u2goihce_logo%20afinsas.png";

console.log('API Base URL:', API_BASE);

// ==================== UTILIDADES DE FORMATO ====================

// Formato de moneda colombiana: $1.234.567,89
const formatMoney = (value) => {
  if (value === null || value === undefined || value === "") return "";
  const num = parseFloat(value);
  if (isNaN(num)) return value;
  
  // Formato colombiano: puntos para miles, coma para decimales
  const parts = num.toFixed(2).split(".");
  const intPart = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  const decPart = parts[1];
  
  // Si no hay decimales significativos, no mostrarlos
  if (decPart === "00") {
    return `$${intPart}`;
  }
  return `$${intPart},${decPart}`;
};

// Formato de cédula: 12.345.678
const formatCedula = (value) => {
  if (!value) return "";
  // Eliminar cualquier caracter no numérico
  const cleanValue = String(value).replace(/\D/g, "");
  // Agregar puntos cada 3 dígitos desde la derecha
  return cleanValue.replace(/\B(?=(\d{3})+(?!\d))/g, ".");
};

// Formato de NIT: 123.456.789-0 (con dígito de verificación)
const formatNIT = (value) => {
  if (!value) return "";
  const cleanValue = String(value).replace(/\D/g, "");
  
  if (cleanValue.length <= 1) return cleanValue;
  
  // El último dígito es el de verificación
  const mainPart = cleanValue.slice(0, -1);
  const verificationDigit = cleanValue.slice(-1);
  
  // Formatear la parte principal con puntos
  const formattedMain = mainPart.replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  
  return `${formattedMain}-${verificationDigit}`;
};

// Función para limpiar formato al guardar (solo números)
const cleanNumber = (value) => {
  if (!value) return "";
  return String(value).replace(/\D/g, "");
};

// Auth Context
const AuthContext = createContext(null);
const useAuth = () => useContext(AuthContext);

// Create authenticated API functions
const createApi = (token) => {
  const headers = {
    'Authorization': `Bearer ${token}`,
    'Content-Type': 'application/json'
  };
  
  return {
    get: async (endpoint, options = {}) => {
      const url = `${API_BASE}${endpoint}`;
      console.log('GET request to:', url);
      return axios.get(url, { headers, ...options });
    },
    post: async (endpoint, data, options = {}) => {
      const url = `${API_BASE}${endpoint}`;
      console.log('POST request to:', url);
      return axios.post(url, data, { headers, ...options });
    },
    put: async (endpoint, data, options = {}) => {
      const url = `${API_BASE}${endpoint}`;
      console.log('PUT request to:', url);
      return axios.put(url, data, { headers, ...options });
    },
    delete: async (endpoint, options = {}) => {
      const url = `${API_BASE}${endpoint}`;
      console.log('DELETE request to:', url);
      return axios.delete(url, { headers, ...options });
    }
  };
};

// ==================== LOGIN COMPONENT ====================
const LoginPage = ({ onLogin }) => {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE}/auth/login`, { username, password });
      if (response.data.message === "Login exitoso") {
        onLogin(response.data.token, response.data.user);
        toast.success(`Bienvenido, ${response.data.user.nombre}`);
      }
    } catch (error) {
      const message = error.response?.data?.detail || "Credenciales inválidas";
      toast.error(message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-900 via-blue-800 to-indigo-900 flex items-center justify-center p-4">
      <Card className="w-full max-w-md">
        <CardHeader className="text-center">
          <div className="mx-auto mb-4">
            <img 
              src={LOGO_AFINSAS} 
              alt="AFINSAS Logo" 
              className="w-24 h-24 object-contain mx-auto"
            />
          </div>
          <CardTitle className="text-2xl">Sistema de Contratación Pública</CardTitle>
          <CardDescription>Ingrese sus credenciales para acceder</CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleLogin} className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="username">Usuario</Label>
              <Input
                id="username"
                type="email"
                placeholder="correo@ejemplo.com"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required
                data-testid="login-username"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="password">Contraseña</Label>
              <Input
                id="password"
                type="password"
                placeholder="********"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                data-testid="login-password"
              />
            </div>
            <Button type="submit" className="w-full" disabled={loading} data-testid="login-submit">
              {loading ? "Ingresando..." : "Ingresar"}
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  );
};

// ==================== SIDEBAR COMPONENT ====================
const Sidebar = ({ activeSection, setActiveSection, onLogout, user }) => {
  const [collapsed, setCollapsed] = useState(false);
  const isAdmin = user?.rol === "admin";

  const menuItems = [
    { id: "dashboard", label: "Dashboard", icon: LayoutDashboard },
    { id: "vigencias", label: "Vigencias", icon: Calendar },
    { id: "proveedores", label: "Proveedores", icon: Users },
    { id: "entidades", label: "Entidades", icon: Building2 },
    { id: "procesos", label: "Procesos", icon: FileText },
    { id: "plantillas", label: "Plantillas", icon: Code },
    ...(isAdmin ? [{ id: "usuarios", label: "Usuarios", icon: User }] : []),
  ];

  return (
    <div className={`bg-slate-900 text-white h-screen transition-all duration-300 ${collapsed ? 'w-16' : 'w-64'} flex flex-col`}>
      <div className="p-4 flex items-center justify-between border-b border-slate-700">
        {!collapsed && (
          <div className="flex items-center gap-2">
            <img 
              src={LOGO_AFINSAS} 
              alt="AFINSAS" 
              className="w-10 h-10 object-contain"
            />
            <span className="font-bold text-sm">Contratación</span>
          </div>
        )}
        {collapsed && (
          <img 
            src={LOGO_AFINSAS} 
            alt="AFINSAS" 
            className="w-8 h-8 object-contain mx-auto"
          />
        )}
        <Button variant="ghost" size="icon" onClick={() => setCollapsed(!collapsed)} className="text-white hover:bg-slate-800">
          {collapsed ? <Menu className="w-4 h-4" /> : <X className="w-4 h-4" />}
        </Button>
      </div>
      
      {/* User Info */}
      {!collapsed && user && (
        <div className="px-4 py-3 border-b border-slate-700">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-blue-600 rounded-full flex items-center justify-center">
              <span className="text-white font-bold">
                {user.nombre?.charAt(0)}{user.apellido?.charAt(0)}
              </span>
            </div>
            <div className="flex-1 min-w-0">
              <p className="text-sm font-medium text-white truncate">
                {user.nombre} {user.apellido}
              </p>
              <p className="text-xs text-slate-400 truncate">{user.email}</p>
              <Badge variant={isAdmin ? "default" : "secondary"} className="mt-1 text-xs">
                {isAdmin ? "Administrador" : "Usuario"}
              </Badge>
            </div>
          </div>
        </div>
      )}
      
      <nav className="flex-1 p-2 overflow-y-auto">
        {menuItems.map((item) => (
          <button
            key={item.id}
            onClick={() => setActiveSection(item.id)}
            className={`w-full flex items-center gap-3 px-3 py-3 rounded-lg mb-1 transition-colors
              ${activeSection === item.id ? 'bg-blue-600 text-white' : 'text-slate-300 hover:bg-slate-800'}`}
            data-testid={`nav-${item.id}`}
          >
            <item.icon className="w-5 h-5 flex-shrink-0" />
            {!collapsed && <span>{item.label}</span>}
          </button>
        ))}
      </nav>
      
      <div className="p-2 border-t border-slate-700">
        <button
          onClick={onLogout}
          className="w-full flex items-center gap-3 px-3 py-3 rounded-lg text-red-400 hover:bg-slate-800 transition-colors"
          data-testid="logout-btn"
        >
          <LogOut className="w-5 h-5 flex-shrink-0" />
          {!collapsed && <span>Cerrar Sesión</span>}
        </button>
      </div>
    </div>
  );
};

// ==================== DASHBOARD COMPONENT ====================
const Dashboard = ({ api }) => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Only fetch if api is a valid axios instance
    if (api && typeof api.get === 'function') {
      fetchStats();
    }
  }, [api]);

  const fetchStats = async () => {
    try {
      setLoading(true);
      setError(null);
      console.log('Fetching stats with api:', typeof api.get);
      const response = await api.get(`/dashboard/stats`);
      console.log('Stats response:', response.data);
      setStats(response.data);
    } catch (err) {
      console.error('Error fetching stats:', err);
      setError('Error al cargar estadísticas');
      toast.error("Error al cargar estadísticas");
    } finally {
      setLoading(false);
    }
  };

  if (!api || typeof api.get !== 'function') {
    return <div className="flex items-center justify-center h-64">Inicializando...</div>;
  }

  if (loading) {
    return <div className="flex items-center justify-center h-64">Cargando...</div>;
  }

  return (
    <div className="space-y-6" data-testid="dashboard">
      <div>
        <h1 className="text-3xl font-bold text-slate-800">Dashboard</h1>
        <p className="text-slate-600">Resumen del sistema de contratación pública</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Vigencias</CardTitle>
            <Calendar className="w-5 h-5 text-blue-600" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{stats?.vigencias || 0}</div>
            <p className="text-xs text-slate-500">Años fiscales registrados</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Personas Naturales</CardTitle>
            <User className="w-5 h-5 text-green-600" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{stats?.personas_naturales || 0}</div>
            <p className="text-xs text-slate-500">Proveedores naturales</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Personas Jurídicas</CardTitle>
            <Briefcase className="w-5 h-5 text-purple-600" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{stats?.personas_juridicas || 0}</div>
            <p className="text-xs text-slate-500">Empresas registradas</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Entidades</CardTitle>
            <Building2 className="w-5 h-5 text-orange-600" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{stats?.entidades || 0}</div>
            <p className="text-xs text-slate-500">Instituciones educativas</p>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

// ==================== VIGENCIAS COMPONENT ====================
const VigenciasModule = ({ api }) => {
  const [vigencias, setVigencias] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [anio, setAnio] = useState("");

  useEffect(() => {
    fetchVigencias();
  }, []);

  const fetchVigencias = async () => {
    try {
      const response = await api.get(`/vigencias`);
      setVigencias(response.data);
    } catch (error) {
      toast.error("Error al cargar vigencias");
    } finally {
      setLoading(false);
    }
  };

  const handleInicializar = async () => {
    try {
      const response = await api.post(`/vigencias/inicializar`);
      toast.success(response.data.message);
      fetchVigencias();
    } catch (error) {
      toast.error("Error al inicializar vigencias");
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post(`/vigencias`, { anio: parseInt(anio), descripcion: `Vigencia fiscal ${anio}` });
      toast.success("Vigencia creada exitosamente");
      setDialogOpen(false);
      setAnio("");
      fetchVigencias();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al crear vigencia");
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Está seguro de eliminar esta vigencia?")) {
      try {
        await api.delete(`/vigencias/${id}`);
        toast.success("Vigencia eliminada exitosamente");
        fetchVigencias();
      } catch (error) {
        toast.error("Error al eliminar vigencia");
      }
    }
  };

  return (
    <div className="space-y-6" data-testid="vigencias-module">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-800">Vigencias</h1>
          <p className="text-slate-600">Gestión de años fiscales (2020-2050)</p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" onClick={handleInicializar} data-testid="inicializar-vigencias-btn">
            Inicializar 2020-2050
          </Button>
          <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
            <DialogTrigger asChild>
              <Button data-testid="add-vigencia-btn">
                <Plus className="w-4 h-4 mr-2" /> Nueva Vigencia
              </Button>
            </DialogTrigger>
            <DialogContent>
              <DialogHeader>
                <DialogTitle>Nueva Vigencia</DialogTitle>
                <DialogDescription>Agregar un nuevo año fiscal</DialogDescription>
              </DialogHeader>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="space-y-2">
                  <Label>Año *</Label>
                  <Input
                    type="number"
                    min="2020"
                    max="2050"
                    value={anio}
                    onChange={(e) => setAnio(e.target.value)}
                    placeholder="Ej: 2025"
                    required
                    data-testid="vigencia-anio"
                  />
                </div>
                <DialogFooter>
                  <Button type="button" variant="outline" onClick={() => setDialogOpen(false)}>
                    Cancelar
                  </Button>
                  <Button type="submit" data-testid="save-vigencia-btn">
                    Guardar
                  </Button>
                </DialogFooter>
              </form>
            </DialogContent>
        </Dialog>
        </div>
      </div>

      <Card>
        <CardContent className="pt-6">
          {loading ? (
            <div className="text-center py-8">Cargando...</div>
          ) : vigencias.length === 0 ? (
            <div className="text-center py-8 text-slate-500">
              No hay vigencias registradas. Haga clic en &quot;Inicializar 2020-2050&quot; para crear todas las vigencias.
            </div>
          ) : (
            <div className="grid grid-cols-4 md:grid-cols-6 lg:grid-cols-8 gap-3">
              {vigencias.map((vigencia) => (
                <div
                  key={vigencia.id}
                  className="relative group p-4 bg-slate-50 rounded-lg text-center hover:bg-slate-100 transition-colors"
                >
                  <div className="text-lg font-bold text-slate-800">{vigencia.anio}</div>
                  <Badge variant={vigencia.activa ? "default" : "secondary"} className="mt-1">
                    {vigencia.activa ? "Activa" : "Inactiva"}
                  </Badge>
                  <button
                    onClick={() => handleDelete(vigencia.id)}
                    className="absolute top-1 right-1 opacity-0 group-hover:opacity-100 transition-opacity p-1 hover:bg-red-100 rounded"
                  >
                    <Trash2 className="w-3 h-3 text-red-500" />
                  </button>
                </div>
              ))}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
};

// ==================== PROVEEDORES COMPONENT ====================
const ProveedoresModule = ({ api }) => {
  const [activeTab, setActiveTab] = useState("naturales");
  
  return (
    <div className="space-y-6" data-testid="proveedores-module">
      <div>
        <h1 className="text-3xl font-bold text-slate-800">Proveedores</h1>
        <p className="text-slate-600">Gestión de personas naturales y jurídicas</p>
      </div>

      <Tabs value={activeTab} onValueChange={setActiveTab}>
        <TabsList className="grid w-full max-w-md grid-cols-2">
          <TabsTrigger value="naturales" data-testid="tab-naturales">
            <User className="w-4 h-4 mr-2" /> Personas Naturales
          </TabsTrigger>
          <TabsTrigger value="juridicas" data-testid="tab-juridicas">
            <Briefcase className="w-4 h-4 mr-2" /> Personas Jurídicas
          </TabsTrigger>
        </TabsList>
        
        <TabsContent value="naturales">
          <PersonasNaturalesSection api={api} />
        </TabsContent>
        
        <TabsContent value="juridicas">
          <PersonasJuridicasSection api={api} />
        </TabsContent>
      </Tabs>
    </div>
  );
};

// ==================== PERSONAS NATURALES SECTION ====================
const PersonasNaturalesSection = ({ api }) => {
  const [personas, setPersonas] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [importDialogOpen, setImportDialogOpen] = useState(false);
  const [importing, setImporting] = useState(false);
  const [editingPersona, setEditingPersona] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [formData, setFormData] = useState({
    nombres: "",
    apellidos: "",
    cedula: "",
    direccion: "",
    telefono: "",
    correo: "",
  });

  useEffect(() => {
    fetchPersonas();
  }, []);

  const fetchPersonas = async () => {
    try {
      const response = await api.get(`/personas-naturales`);
      setPersonas(response.data);
    } catch (error) {
      toast.error("Error al cargar personas naturales");
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingPersona) {
        await api.put(`/personas-naturales/${editingPersona.id}`, formData);
        toast.success("Persona actualizada exitosamente");
      } else {
        await api.post(`/personas-naturales`, formData);
        toast.success("Persona creada exitosamente");
      }
      setDialogOpen(false);
      resetForm();
      fetchPersonas();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al guardar persona");
    }
  };

  const handleEdit = (persona) => {
    setEditingPersona(persona);
    setFormData({
      nombres: persona.nombres || "",
      apellidos: persona.apellidos || "",
      cedula: persona.cedula || "",
      direccion: persona.direccion || "",
      telefono: persona.telefono || "",
      correo: persona.correo || "",
    });
    setDialogOpen(true);
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Está seguro de eliminar esta persona?")) {
      try {
        await api.delete(`/personas-naturales/${id}`);
        toast.success("Persona eliminada exitosamente");
        fetchPersonas();
      } catch (error) {
        toast.error("Error al eliminar persona");
      }
    }
  };

  const resetForm = () => {
    setEditingPersona(null);
    setFormData({
      nombres: "",
      apellidos: "",
      cedula: "",
      direccion: "",
      telefono: "",
      correo: "",
    });
  };

  const handleImportExcel = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    
    setImporting(true);
    const formData = new FormData();
    formData.append('file', file);
    
    try {
      const response = await api.post('/import/personas-naturales', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      toast.success(`Importación exitosa: ${response.data.imported} registros importados, ${response.data.skipped} omitidos`);
      if (response.data.errors?.length > 0) {
        toast.warning(`Errores: ${response.data.errors.join(', ')}`);
      }
      fetchPersonas();
      setImportDialogOpen(false);
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al importar archivo");
    } finally {
      setImporting(false);
      e.target.value = '';
    }
  };

  const handleDownloadPlantilla = async () => {
    try {
      const response = await api.get('/import/plantilla/personas-naturales', {
        responseType: 'blob'
      });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'plantilla_personas_naturales.xlsx');
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      toast.error("Error al descargar plantilla");
    }
  };

  const filteredPersonas = personas.filter(
    (p) =>
      `${p.nombres} ${p.apellidos}`.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.cedula.includes(searchTerm)
  );

  return (
    <Card>
      <CardHeader>
        <div className="flex justify-between items-center">
          <div className="flex items-center gap-4">
            <Search className="w-5 h-5 text-slate-400" />
            <Input
              placeholder="Buscar por nombre o cédula..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="max-w-sm"
              data-testid="search-naturales"
            />
          </div>
          <div className="flex gap-2">
            {/* Botón Importar Excel */}
            <Dialog open={importDialogOpen} onOpenChange={setImportDialogOpen}>
              <DialogTrigger asChild>
                <Button variant="outline" className="border-green-500 text-green-600 hover:bg-green-50">
                  <Upload className="w-4 h-4 mr-2" /> Importar Excel
                </Button>
              </DialogTrigger>
              <DialogContent>
                <DialogHeader>
                  <DialogTitle>Importar Personas Naturales desde Excel</DialogTitle>
                  <DialogDescription>
                    Suba un archivo Excel con los datos de las personas naturales a importar.
                  </DialogDescription>
                </DialogHeader>
                <div className="space-y-4 py-4">
                  <div className="bg-blue-50 p-4 rounded-lg">
                    <p className="text-sm font-medium text-blue-800 mb-2">Columnas requeridas:</p>
                    <ul className="text-sm text-blue-700 list-disc list-inside">
                      <li><strong>cedula</strong> - Número de cédula (obligatorio)</li>
                      <li><strong>nombres</strong> - Nombres de la persona (obligatorio)</li>
                      <li><strong>apellidos</strong> - Apellidos de la persona (obligatorio)</li>
                      <li>direccion - Dirección (opcional)</li>
                      <li>telefono - Teléfono (opcional)</li>
                      <li>correo - Correo electrónico (opcional)</li>
                    </ul>
                  </div>
                  <Button variant="outline" onClick={handleDownloadPlantilla} className="w-full">
                    <Download className="w-4 h-4 mr-2" /> Descargar Plantilla de Ejemplo
                  </Button>
                  <div className="border-2 border-dashed border-slate-300 rounded-lg p-6 text-center">
                    <input
                      type="file"
                      accept=".xlsx,.xls"
                      onChange={handleImportExcel}
                      className="hidden"
                      id="import-naturales"
                      disabled={importing}
                    />
                    <label htmlFor="import-naturales" className="cursor-pointer">
                      <Upload className="w-12 h-12 mx-auto text-slate-400 mb-2" />
                      <p className="text-sm text-slate-600">
                        {importing ? "Importando..." : "Haga clic para seleccionar archivo Excel"}
                      </p>
                      <p className="text-xs text-slate-400 mt-1">Formatos: .xlsx, .xls</p>
                    </label>
                  </div>
                </div>
              </DialogContent>
            </Dialog>
            
            {/* Botón Nueva Persona */}
            <Dialog open={dialogOpen} onOpenChange={(open) => { setDialogOpen(open); if (!open) resetForm(); }}>
              <DialogTrigger asChild>
                <Button data-testid="add-natural-btn">
                  <Plus className="w-4 h-4 mr-2" /> Nueva Persona Natural
                </Button>
              </DialogTrigger>
            <DialogContent className="max-w-lg">
              <DialogHeader>
                <DialogTitle>{editingPersona ? "Editar Persona Natural" : "Nueva Persona Natural"}</DialogTitle>
                <DialogDescription>Complete los datos de la persona natural</DialogDescription>
              </DialogHeader>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <Label>Nombres *</Label>
                    <Input
                      value={formData.nombres}
                      onChange={(e) => setFormData({ ...formData, nombres: e.target.value })}
                      placeholder="Nombres"
                      required
                      data-testid="natural-nombres"
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>Apellidos *</Label>
                    <Input
                      value={formData.apellidos}
                      onChange={(e) => setFormData({ ...formData, apellidos: e.target.value })}
                      placeholder="Apellidos"
                      required
                      data-testid="natural-apellidos"
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>Cédula *</Label>
                    <Input
                      value={formatCedula(formData.cedula)}
                      onChange={(e) => setFormData({ ...formData, cedula: cleanNumber(e.target.value) })}
                      placeholder="12.345.678"
                      required
                      data-testid="natural-cedula"
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>Teléfono *</Label>
                    <Input
                      value={formData.telefono}
                      onChange={(e) => setFormData({ ...formData, telefono: e.target.value })}
                      placeholder="000 000 0000"
                      required
                      data-testid="natural-telefono"
                    />
                  </div>
                  <div className="col-span-2 space-y-2">
                    <Label>Dirección *</Label>
                    <Input
                      value={formData.direccion}
                      onChange={(e) => setFormData({ ...formData, direccion: e.target.value })}
                      placeholder="Dirección completa"
                      required
                      data-testid="natural-direccion"
                    />
                  </div>
                  <div className="col-span-2 space-y-2">
                    <Label>Correo Electrónico *</Label>
                    <Input
                      type="email"
                      value={formData.correo}
                      onChange={(e) => setFormData({ ...formData, correo: e.target.value })}
                      placeholder="correo@ejemplo.com"
                      required
                      data-testid="natural-correo"
                    />
                  </div>
                </div>
                <DialogFooter>
                  <Button type="button" variant="outline" onClick={() => { setDialogOpen(false); resetForm(); }}>
                    Cancelar
                  </Button>
                  <Button type="submit" data-testid="save-natural-btn">
                    {editingPersona ? "Actualizar" : "Guardar"}
                  </Button>
                </DialogFooter>
              </form>
            </DialogContent>
          </Dialog>
          </div>
        </div>
      </CardHeader>
      <CardContent>
        {loading ? (
          <div className="text-center py-8">Cargando...</div>
        ) : filteredPersonas.length === 0 ? (
          <div className="text-center py-8 text-slate-500">
            {searchTerm ? "No se encontraron personas" : "No hay personas naturales registradas"}
          </div>
        ) : (
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Nombres</TableHead>
                <TableHead>Apellidos</TableHead>
                <TableHead>Cédula</TableHead>
                <TableHead>Teléfono</TableHead>
                <TableHead>Correo</TableHead>
                <TableHead className="text-right">Acciones</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {filteredPersonas.map((persona) => (
                <TableRow key={persona.id}>
                  <TableCell className="font-medium">{persona.nombres}</TableCell>
                  <TableCell>{persona.apellidos}</TableCell>
                  <TableCell>{formatCedula(persona.cedula)}</TableCell>
                  <TableCell>{persona.telefono}</TableCell>
                  <TableCell>{persona.correo}</TableCell>
                  <TableCell className="text-right">
                    <Button variant="ghost" size="icon" onClick={() => handleEdit(persona)}>
                      <Edit className="w-4 h-4" />
                    </Button>
                    <Button variant="ghost" size="icon" onClick={() => handleDelete(persona.id)}>
                      <Trash2 className="w-4 h-4 text-red-500" />
                    </Button>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        )}
      </CardContent>
    </Card>
  );
};

// ==================== PERSONAS JURÍDICAS SECTION ====================
const PersonasJuridicasSection = ({ api }) => {
  const [personas, setPersonas] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [importDialogOpen, setImportDialogOpen] = useState(false);
  const [importing, setImporting] = useState(false);
  const [editingPersona, setEditingPersona] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [formData, setFormData] = useState({
    razon_social: "",
    identificacion: "",
    direccion: "",
    telefono: "",
    correo: "",
    representante_legal_nombre: "",
    representante_legal_cedula: "",
  });

  useEffect(() => {
    fetchPersonas();
  }, []);

  const fetchPersonas = async () => {
    try {
      const response = await api.get(`/personas-juridicas`);
      setPersonas(response.data);
    } catch (error) {
      toast.error("Error al cargar personas jurídicas");
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingPersona) {
        await api.put(`/personas-juridicas/${editingPersona.id}`, formData);
        toast.success("Empresa actualizada exitosamente");
      } else {
        await api.post(`/personas-juridicas`, formData);
        toast.success("Empresa creada exitosamente");
      }
      setDialogOpen(false);
      resetForm();
      fetchPersonas();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al guardar empresa");
    }
  };

  const handleEdit = (persona) => {
    setEditingPersona(persona);
    setFormData({
      razon_social: persona.razon_social || "",
      identificacion: persona.identificacion || "",
      direccion: persona.direccion || "",
      telefono: persona.telefono || "",
      correo: persona.correo || "",
      representante_legal_nombre: persona.representante_legal_nombre || "",
      representante_legal_cedula: persona.representante_legal_cedula || "",
    });
    setDialogOpen(true);
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Está seguro de eliminar esta empresa?")) {
      try {
        await api.delete(`/personas-juridicas/${id}`);
        toast.success("Empresa eliminada exitosamente");
        fetchPersonas();
      } catch (error) {
        toast.error("Error al eliminar empresa");
      }
    }
  };

  const resetForm = () => {
    setEditingPersona(null);
    setFormData({
      razon_social: "",
      identificacion: "",
      direccion: "",
      telefono: "",
      correo: "",
      representante_legal_nombre: "",
      representante_legal_cedula: "",
    });
  };

  const handleImportExcel = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    
    setImporting(true);
    const formDataUpload = new FormData();
    formDataUpload.append('file', file);
    
    try {
      const response = await api.post('/import/personas-juridicas', formDataUpload, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      toast.success(`Importación exitosa: ${response.data.imported} registros importados, ${response.data.skipped} omitidos`);
      if (response.data.errors?.length > 0) {
        toast.warning(`Errores: ${response.data.errors.join(', ')}`);
      }
      fetchPersonas();
      setImportDialogOpen(false);
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al importar archivo");
    } finally {
      setImporting(false);
      e.target.value = '';
    }
  };

  const handleDownloadPlantilla = async () => {
    try {
      const response = await api.get('/import/plantilla/personas-juridicas', {
        responseType: 'blob'
      });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'plantilla_personas_juridicas.xlsx');
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      toast.error("Error al descargar plantilla");
    }
  };

  const filteredPersonas = personas.filter(
    (p) =>
      p.razon_social.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.identificacion.includes(searchTerm)
  );

  return (
    <Card>
      <CardHeader>
        <div className="flex justify-between items-center">
          <div className="flex items-center gap-4">
            <Search className="w-5 h-5 text-slate-400" />
            <Input
              placeholder="Buscar por razón social o NIT..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="max-w-sm"
              data-testid="search-juridicas"
            />
          </div>
          <div className="flex gap-2">
            {/* Botón Importar Excel */}
            <Dialog open={importDialogOpen} onOpenChange={setImportDialogOpen}>
              <DialogTrigger asChild>
                <Button variant="outline" className="border-green-500 text-green-600 hover:bg-green-50">
                  <Upload className="w-4 h-4 mr-2" /> Importar Excel
                </Button>
              </DialogTrigger>
              <DialogContent>
                <DialogHeader>
                  <DialogTitle>Importar Personas Jurídicas desde Excel</DialogTitle>
                  <DialogDescription>
                    Suba un archivo Excel con los datos de las empresas a importar.
                  </DialogDescription>
                </DialogHeader>
                <div className="space-y-4 py-4">
                  <div className="bg-blue-50 p-4 rounded-lg">
                    <p className="text-sm font-medium text-blue-800 mb-2">Columnas requeridas:</p>
                    <ul className="text-sm text-blue-700 list-disc list-inside">
                      <li><strong>identificacion</strong> o <strong>nit</strong> - NIT de la empresa (obligatorio)</li>
                      <li><strong>razon_social</strong> - Nombre de la empresa (obligatorio)</li>
                      <li>representante_legal_nombre (opcional)</li>
                      <li>representante_legal_cedula (opcional)</li>
                      <li>direccion, telefono, correo (opcionales)</li>
                    </ul>
                  </div>
                  <Button variant="outline" onClick={handleDownloadPlantilla} className="w-full">
                    <Download className="w-4 h-4 mr-2" /> Descargar Plantilla de Ejemplo
                  </Button>
                  <div className="border-2 border-dashed border-slate-300 rounded-lg p-6 text-center">
                    <input
                      type="file"
                      accept=".xlsx,.xls"
                      onChange={handleImportExcel}
                      className="hidden"
                      id="import-juridicas"
                      disabled={importing}
                    />
                    <label htmlFor="import-juridicas" className="cursor-pointer">
                      <Upload className="w-12 h-12 mx-auto text-slate-400 mb-2" />
                      <p className="text-sm text-slate-600">
                        {importing ? "Importando..." : "Haga clic para seleccionar archivo Excel"}
                      </p>
                      <p className="text-xs text-slate-400 mt-1">Formatos: .xlsx, .xls</p>
                    </label>
                  </div>
                </div>
              </DialogContent>
            </Dialog>
            
            {/* Botón Nueva Persona Jurídica */}
            <Dialog open={dialogOpen} onOpenChange={(open) => { setDialogOpen(open); if (!open) resetForm(); }}>
              <DialogTrigger asChild>
                <Button data-testid="add-juridica-btn">
                  <Plus className="w-4 h-4 mr-2" /> Nueva Persona Jurídica
                </Button>
              </DialogTrigger>
            <DialogContent className="max-w-lg">
              <DialogHeader>
                <DialogTitle>{editingPersona ? "Editar Persona Jurídica" : "Nueva Persona Jurídica"}</DialogTitle>
                <DialogDescription>Complete los datos de la empresa</DialogDescription>
              </DialogHeader>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div className="col-span-2 space-y-2">
                    <Label>Razón Social *</Label>
                    <Input
                      value={formData.razon_social}
                      onChange={(e) => setFormData({ ...formData, razon_social: e.target.value })}
                      placeholder="Nombre de la empresa"
                      required
                      data-testid="juridica-razon-social"
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>Identificación (NIT) *</Label>
                    <Input
                      value={formatNIT(formData.identificacion)}
                      onChange={(e) => setFormData({ ...formData, identificacion: cleanNumber(e.target.value) })}
                      placeholder="123.456.789-0"
                      required
                      data-testid="juridica-identificacion"
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>Teléfono *</Label>
                    <Input
                      value={formData.telefono}
                      onChange={(e) => setFormData({ ...formData, telefono: e.target.value })}
                      placeholder="000 000 0000"
                      required
                      data-testid="juridica-telefono"
                    />
                  </div>
                  <div className="col-span-2 space-y-2">
                    <Label>Dirección *</Label>
                    <Input
                      value={formData.direccion}
                      onChange={(e) => setFormData({ ...formData, direccion: e.target.value })}
                      placeholder="Dirección completa"
                      required
                      data-testid="juridica-direccion"
                    />
                  </div>
                  <div className="col-span-2 space-y-2">
                    <Label>Correo Electrónico *</Label>
                    <Input
                      type="email"
                      value={formData.correo}
                      onChange={(e) => setFormData({ ...formData, correo: e.target.value })}
                      placeholder="correo@empresa.com"
                      required
                      data-testid="juridica-correo"
                    />
                  </div>
                  <Separator className="col-span-2" />
                  <div className="col-span-2">
                    <Label className="text-sm font-semibold">Representante Legal</Label>
                  </div>
                  <div className="space-y-2">
                    <Label>Nombre del Representante *</Label>
                    <Input
                      value={formData.representante_legal_nombre}
                      onChange={(e) => setFormData({ ...formData, representante_legal_nombre: e.target.value })}
                      placeholder="Nombre completo"
                      required
                      data-testid="juridica-rep-nombre"
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>Cédula del Representante *</Label>
                    <Input
                      value={formatCedula(formData.representante_legal_cedula)}
                      onChange={(e) => setFormData({ ...formData, representante_legal_cedula: cleanNumber(e.target.value) })}
                      placeholder="12.345.678"
                      required
                      data-testid="juridica-rep-cedula"
                    />
                  </div>
                </div>
                <DialogFooter>
                  <Button type="button" variant="outline" onClick={() => { setDialogOpen(false); resetForm(); }}>
                    Cancelar
                  </Button>
                  <Button type="submit" data-testid="save-juridica-btn">
                    {editingPersona ? "Actualizar" : "Guardar"}
                  </Button>
                </DialogFooter>
              </form>
            </DialogContent>
          </Dialog>
          </div>
        </div>
      </CardHeader>
      <CardContent>
        {loading ? (
          <div className="text-center py-8">Cargando...</div>
        ) : filteredPersonas.length === 0 ? (
          <div className="text-center py-8 text-slate-500">
            {searchTerm ? "No se encontraron empresas" : "No hay personas jurídicas registradas"}
          </div>
        ) : (
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Razón Social</TableHead>
                <TableHead>NIT</TableHead>
                <TableHead>Representante Legal</TableHead>
                <TableHead>Teléfono</TableHead>
                <TableHead>Correo</TableHead>
                <TableHead className="text-right">Acciones</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {filteredPersonas.map((persona) => (
                <TableRow key={persona.id}>
                  <TableCell className="font-medium">{persona.razon_social}</TableCell>
                  <TableCell>{formatNIT(persona.identificacion)}</TableCell>
                  <TableCell>
                    <div>{persona.representante_legal_nombre}</div>
                    <div className="text-xs text-slate-500">C.C. {formatCedula(persona.representante_legal_cedula)}</div>
                  </TableCell>
                  <TableCell>{persona.telefono}</TableCell>
                  <TableCell>{persona.correo}</TableCell>
                  <TableCell className="text-right">
                    <Button variant="ghost" size="icon" onClick={() => handleEdit(persona)}>
                      <Edit className="w-4 h-4" />
                    </Button>
                    <Button variant="ghost" size="icon" onClick={() => handleDelete(persona.id)}>
                      <Trash2 className="w-4 h-4 text-red-500" />
                    </Button>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        )}
      </CardContent>
    </Card>
  );
};

// ==================== ENTIDADES COMPONENT ====================
const EntidadesModule = ({ api }) => {
  const [entidades, setEntidades] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [importDialogOpen, setImportDialogOpen] = useState(false);
  const [importing, setImporting] = useState(false);
  const [editingEntidad, setEditingEntidad] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [formData, setFormData] = useState({
    nombre: "",
    nit: "",
    municipio: "",
    direccion: "",
    telefono: "",
    correo: "",
    rector_nombre: "",
    rector_cedula: "",
    logo_entidad: "",
    logo_firma_rector: "",
  });

  useEffect(() => {
    fetchEntidades();
  }, []);

  const fetchEntidades = async () => {
    try {
      const response = await api.get(`/entidades`);
      setEntidades(response.data);
    } catch (error) {
      toast.error("Error al cargar entidades");
    } finally {
      setLoading(false);
    }
  };

  const handleImageUpload = (e, field) => {
    const file = e.target.files[0];
    if (file) {
      if (file.size > 2 * 1024 * 1024) {
        toast.error("La imagen no debe superar 2MB");
        return;
      }
      const reader = new FileReader();
      reader.onloadend = () => {
        setFormData({ ...formData, [field]: reader.result });
      };
      reader.readAsDataURL(file);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingEntidad) {
        await api.put(`/entidades/${editingEntidad.id}`, formData);
        toast.success("Entidad actualizada exitosamente");
      } else {
        await api.post(`/entidades`, formData);
        toast.success("Entidad creada exitosamente");
      }
      setDialogOpen(false);
      resetForm();
      fetchEntidades();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al guardar entidad");
    }
  };

  const handleEdit = (entidad) => {
    setEditingEntidad(entidad);
    setFormData({
      nombre: entidad.nombre || "",
      nit: entidad.nit || "",
      municipio: entidad.municipio || "",
      direccion: entidad.direccion || "",
      telefono: entidad.telefono || "",
      correo: entidad.correo || "",
      rector_nombre: entidad.rector_nombre || "",
      rector_cedula: entidad.rector_cedula || "",
      logo_entidad: entidad.logo_entidad || "",
      logo_firma_rector: entidad.logo_firma_rector || "",
    });
    setDialogOpen(true);
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Está seguro de eliminar esta entidad?")) {
      try {
        await api.delete(`/entidades/${id}`);
        toast.success("Entidad eliminada exitosamente");
        fetchEntidades();
      } catch (error) {
        toast.error("Error al eliminar entidad");
      }
    }
  };

  const resetForm = () => {
    setEditingEntidad(null);
    setFormData({
      nombre: "",
      nit: "",
      municipio: "",
      direccion: "",
      telefono: "",
      correo: "",
      rector_nombre: "",
      rector_cedula: "",
      logo_entidad: "",
      logo_firma_rector: "",
    });
  };

  const handleImportExcel = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    
    setImporting(true);
    const formDataUpload = new FormData();
    formDataUpload.append('file', file);
    
    try {
      const response = await api.post('/import/entidades', formDataUpload, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      toast.success(`Importación exitosa: ${response.data.imported} registros importados, ${response.data.skipped} omitidos`);
      if (response.data.errors?.length > 0) {
        toast.warning(`Errores: ${response.data.errors.join(', ')}`);
      }
      fetchEntidades();
      setImportDialogOpen(false);
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al importar archivo");
    } finally {
      setImporting(false);
      e.target.value = '';
    }
  };

  const handleDownloadPlantilla = async () => {
    try {
      const response = await api.get('/import/plantilla/entidades', {
        responseType: 'blob'
      });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'plantilla_entidades.xlsx');
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      toast.error("Error al descargar plantilla");
    }
  };

  const filteredEntidades = entidades.filter(
    (e) =>
      e.nombre.toLowerCase().includes(searchTerm.toLowerCase()) ||
      e.nit.includes(searchTerm)
  );

  return (
    <div className="space-y-6" data-testid="entidades-module">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-800">Entidades</h1>
          <p className="text-slate-600">Gestión de instituciones educativas</p>
        </div>
        <div className="flex gap-2">
          {/* Botón Importar Excel */}
          <Dialog open={importDialogOpen} onOpenChange={setImportDialogOpen}>
            <DialogTrigger asChild>
              <Button variant="outline" className="border-green-500 text-green-600 hover:bg-green-50">
                <Upload className="w-4 h-4 mr-2" /> Importar Excel
              </Button>
            </DialogTrigger>
            <DialogContent>
              <DialogHeader>
                <DialogTitle>Importar Entidades desde Excel</DialogTitle>
                <DialogDescription>
                  Suba un archivo Excel con los datos de las entidades a importar.
                </DialogDescription>
              </DialogHeader>
              <div className="space-y-4 py-4">
                <div className="bg-blue-50 p-4 rounded-lg">
                  <p className="text-sm font-medium text-blue-800 mb-2">Columnas requeridas:</p>
                  <ul className="text-sm text-blue-700 list-disc list-inside">
                    <li><strong>nit</strong> - NIT de la entidad (obligatorio)</li>
                    <li><strong>nombre</strong> - Nombre de la entidad (obligatorio)</li>
                    <li><strong>municipio</strong> - Municipio (obligatorio)</li>
                    <li>direccion, telefono, correo (opcionales)</li>
                    <li>rector_nombre, rector_cedula (opcionales)</li>
                  </ul>
                </div>
                <Button variant="outline" onClick={handleDownloadPlantilla} className="w-full">
                  <Download className="w-4 h-4 mr-2" /> Descargar Plantilla de Ejemplo
                </Button>
                <div className="border-2 border-dashed border-slate-300 rounded-lg p-6 text-center">
                  <input
                    type="file"
                    accept=".xlsx,.xls"
                    onChange={handleImportExcel}
                    className="hidden"
                    id="import-entidades"
                    disabled={importing}
                  />
                  <label htmlFor="import-entidades" className="cursor-pointer">
                    <Upload className="w-12 h-12 mx-auto text-slate-400 mb-2" />
                    <p className="text-sm text-slate-600">
                      {importing ? "Importando..." : "Haga clic para seleccionar archivo Excel"}
                    </p>
                    <p className="text-xs text-slate-400 mt-1">Formatos: .xlsx, .xls</p>
                  </label>
                </div>
              </div>
            </DialogContent>
          </Dialog>
          
          {/* Botón Nueva Entidad */}
          <Dialog open={dialogOpen} onOpenChange={(open) => { setDialogOpen(open); if (!open) resetForm(); }}>
            <DialogTrigger asChild>
              <Button data-testid="add-entidad-btn">
                <Plus className="w-4 h-4 mr-2" /> Nueva Entidad
              </Button>
            </DialogTrigger>
          <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
            <DialogHeader>
              <DialogTitle>{editingEntidad ? "Editar Entidad" : "Nueva Entidad"}</DialogTitle>
              <DialogDescription>Complete los datos de la institución educativa</DialogDescription>
            </DialogHeader>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div className="col-span-2 space-y-2">
                  <Label>Nombre de la Entidad *</Label>
                  <Input
                    value={formData.nombre}
                    onChange={(e) => setFormData({ ...formData, nombre: e.target.value })}
                    placeholder="I.E. EJEMPLO"
                    required
                    data-testid="entidad-nombre"
                  />
                </div>
                <div className="space-y-2">
                  <Label>NIT *</Label>
                  <Input
                    value={formatNIT(formData.nit)}
                    onChange={(e) => setFormData({ ...formData, nit: cleanNumber(e.target.value) })}
                    placeholder="123.456.789-0"
                    required
                    data-testid="entidad-nit"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Municipio *</Label>
                  <Input
                    value={formData.municipio}
                    onChange={(e) => setFormData({ ...formData, municipio: e.target.value })}
                    placeholder="Municipio"
                    required
                    data-testid="entidad-municipio"
                  />
                </div>
                <div className="col-span-2 space-y-2">
                  <Label>Dirección *</Label>
                  <Input
                    value={formData.direccion}
                    onChange={(e) => setFormData({ ...formData, direccion: e.target.value })}
                    placeholder="Dirección completa"
                    required
                    data-testid="entidad-direccion"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Teléfono *</Label>
                  <Input
                    value={formData.telefono}
                    onChange={(e) => setFormData({ ...formData, telefono: e.target.value })}
                    placeholder="000 000 0000"
                    required
                    data-testid="entidad-telefono"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Correo Electrónico *</Label>
                  <Input
                    type="email"
                    value={formData.correo}
                    onChange={(e) => setFormData({ ...formData, correo: e.target.value })}
                    placeholder="correo@institucion.edu.co"
                    required
                    data-testid="entidad-correo"
                  />
                </div>
                
                <Separator className="col-span-2" />
                <div className="col-span-2">
                  <Label className="text-sm font-semibold">Información del Rector</Label>
                </div>
                <div className="space-y-2">
                  <Label>Nombre del Rector *</Label>
                  <Input
                    value={formData.rector_nombre}
                    onChange={(e) => setFormData({ ...formData, rector_nombre: e.target.value })}
                    placeholder="Nombre completo"
                    required
                    data-testid="entidad-rector-nombre"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Cédula del Rector *</Label>
                  <Input
                    value={formatCedula(formData.rector_cedula)}
                    onChange={(e) => setFormData({ ...formData, rector_cedula: cleanNumber(e.target.value) })}
                    placeholder="12.345.678"
                    required
                    data-testid="entidad-rector-cedula"
                  />
                </div>
                
                <Separator className="col-span-2" />
                <div className="col-span-2">
                  <Label className="text-sm font-semibold">Logos e Imágenes</Label>
                </div>
                <div className="space-y-2">
                  <Label>Logo de la Entidad</Label>
                  <div className="flex items-center gap-4">
                    <Input
                      type="file"
                      accept="image/*"
                      onChange={(e) => handleImageUpload(e, 'logo_entidad')}
                      className="hidden"
                      id="logo-entidad-input"
                    />
                    <label
                      htmlFor="logo-entidad-input"
                      className="flex items-center gap-2 px-4 py-2 border rounded-md cursor-pointer hover:bg-slate-50"
                    >
                      <Upload className="w-4 h-4" /> Subir Logo
                    </label>
                    {formData.logo_entidad && (
                      <img src={formData.logo_entidad} alt="Logo" className="w-12 h-12 object-contain border rounded" />
                    )}
                  </div>
                </div>
                <div className="space-y-2">
                  <Label>Firma del Rector</Label>
                  <div className="flex items-center gap-4">
                    <Input
                      type="file"
                      accept="image/*"
                      onChange={(e) => handleImageUpload(e, 'logo_firma_rector')}
                      className="hidden"
                      id="firma-rector-input"
                    />
                    <label
                      htmlFor="firma-rector-input"
                      className="flex items-center gap-2 px-4 py-2 border rounded-md cursor-pointer hover:bg-slate-50"
                    >
                      <Upload className="w-4 h-4" /> Subir Firma
                    </label>
                    {formData.logo_firma_rector && (
                      <img src={formData.logo_firma_rector} alt="Firma" className="w-16 h-12 object-contain border rounded" />
                    )}
                  </div>
                </div>
              </div>
              <DialogFooter>
                <Button type="button" variant="outline" onClick={() => { setDialogOpen(false); resetForm(); }}>
                  Cancelar
                </Button>
                <Button type="submit" data-testid="save-entidad-btn">
                  {editingEntidad ? "Actualizar" : "Guardar"}
                </Button>
              </DialogFooter>
            </form>
          </DialogContent>
        </Dialog>
        </div>
      </div>

      <Card>
        <CardHeader>
          <div className="flex items-center gap-4">
            <Search className="w-5 h-5 text-slate-400" />
            <Input
              placeholder="Buscar por nombre o NIT..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="max-w-sm"
              data-testid="search-entidades"
            />
          </div>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="text-center py-8">Cargando...</div>
          ) : filteredEntidades.length === 0 ? (
            <div className="text-center py-8 text-slate-500">
              {searchTerm ? "No se encontraron entidades" : "No hay entidades registradas"}
            </div>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Logo</TableHead>
                  <TableHead>Nombre</TableHead>
                  <TableHead>NIT</TableHead>
                  <TableHead>Municipio</TableHead>
                  <TableHead>Rector</TableHead>
                  <TableHead>Correo</TableHead>
                  <TableHead className="text-right">Acciones</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {filteredEntidades.map((entidad) => (
                  <TableRow key={entidad.id}>
                    <TableCell>
                      {entidad.logo_entidad ? (
                        <img src={entidad.logo_entidad} alt="Logo" className="w-10 h-10 object-contain rounded" />
                      ) : (
                        <div className="w-10 h-10 bg-slate-100 rounded flex items-center justify-center">
                          <Image className="w-5 h-5 text-slate-400" />
                        </div>
                      )}
                    </TableCell>
                    <TableCell className="font-medium">{entidad.nombre}</TableCell>
                    <TableCell>{formatNIT(entidad.nit)}</TableCell>
                    <TableCell>{entidad.municipio}</TableCell>
                    <TableCell>
                      <div>{entidad.rector_nombre}</div>
                      <div className="text-xs text-slate-500">C.C. {formatCedula(entidad.rector_cedula)}</div>
                    </TableCell>
                    <TableCell>{entidad.correo}</TableCell>
                    <TableCell className="text-right">
                      <Button variant="ghost" size="icon" onClick={() => handleEdit(entidad)}>
                        <Edit className="w-4 h-4" />
                      </Button>
                      <Button variant="ghost" size="icon" onClick={() => handleDelete(entidad.id)}>
                        <Trash2 className="w-4 h-4 text-red-500" />
                      </Button>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>
    </div>
  );
};

// ==================== MAIN APP ====================
export default function App() {
  const [token, setToken] = useState(null);
  const [user, setUser] = useState(null);
  const [activeSection, setActiveSection] = useState("dashboard");
  const [api, setApi] = useState(null);
  const [isReady, setIsReady] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const checkAuth = async () => {
      const savedToken = localStorage.getItem("auth_token");
      const savedUser = localStorage.getItem("auth_user");
      
      if (savedToken && savedUser) {
        const newApi = createApi(savedToken);
        try {
          // Verify token is still valid
          const response = await newApi.get("/auth/me");
          setToken(savedToken);
          setUser(response.data);
          setApi(newApi);
          localStorage.setItem("auth_user", JSON.stringify(response.data));
          setIsReady(true);
        } catch (error) {
          // Token expired or invalid, clear storage
          console.log("Token inválido, limpiando sesión...");
          localStorage.removeItem("auth_token");
          localStorage.removeItem("auth_user");
          setToken(null);
          setUser(null);
          setApi(null);
          setIsReady(false);
        }
      }
      setIsLoading(false);
    };
    
    checkAuth();
  }, []);

  const handleLogin = (newToken, userData) => {
    const newApi = createApi(newToken);
    setToken(newToken);
    setUser(userData);
    setApi(newApi);
    setIsReady(true);
    localStorage.setItem("auth_token", newToken);
    localStorage.setItem("auth_user", JSON.stringify(userData));
  };

  const handleLogout = async () => {
    try {
      if (api) {
        await api.post("/auth/logout");
      }
    } catch (e) {
      // Ignore logout errors
    }
    setToken(null);
    setUser(null);
    setApi(null);
    setIsReady(false);
    localStorage.removeItem("auth_token");
    localStorage.removeItem("auth_user");
    toast.success("Sesión cerrada");
  };

  // Mostrar loading mientras verifica autenticación
  if (isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-900 via-blue-800 to-indigo-900 flex items-center justify-center">
        <div className="text-white text-xl">Cargando...</div>
      </div>
    );
  }

  // Mostrar login si no está autenticado
  if (!isReady || !token || !api || !user) {
    return (
      <>
        <Toaster position="top-right" richColors />
        <LoginPage onLogin={handleLogin} />
      </>
    );
  }

  return (
    <>
      <Toaster position="top-right" richColors />
      <AuthContext.Provider value={{ token, api, user }}>
        <div className="flex h-screen bg-slate-100">
          <Sidebar
            activeSection={activeSection}
            setActiveSection={setActiveSection}
            onLogout={handleLogout}
            user={user}
          />
          <main className="flex-1 overflow-auto p-6">
            {activeSection === "dashboard" && <Dashboard api={api} />}
            {activeSection === "vigencias" && <VigenciasModule api={api} />}
            {activeSection === "proveedores" && <ProveedoresModule api={api} />}
            {activeSection === "entidades" && <EntidadesModule api={api} />}
            {activeSection === "procesos" && <ProcesosModule api={api} />}
            {activeSection === "plantillas" && <PlantillasModule api={api} />}
            {activeSection === "usuarios" && user?.rol === "admin" && <UsuariosModule api={api} />}
          </main>
        </div>
      </AuthContext.Provider>
    </>
  );
}

// ==================== PROCESOS MODULE ====================
const ProcesosModule = ({ api }) => {
  const [procesos, setProcesos] = useState([]);
  const [entidades, setEntidades] = useState([]);
  const [vigencias, setVigencias] = useState([]);
  const [proveedoresNaturales, setProveedoresNaturales] = useState([]);
  const [proveedoresJuridicos, setProveedoresJuridicos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [formatosDialogOpen, setFormatosDialogOpen] = useState(false);
  const [selectedProceso, setSelectedProceso] = useState(null);
  const [formatoViewer, setFormatoViewer] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [formData, setFormData] = useState({
    vigencia: "",
    entidad_id: "",
    objeto_contrato: "",
    tipo_contrato: "Suministro",
    valor_presupuestado: "",
    cdp_numero: "",
    plazo_dias: "",
    fecha_apertura: "",
    fecha_cierre: "",
    rubro_presupuestal: "2.1.2.02.02.008 Otros bienes transportables",
    fuente_recursos: "Gratuidad",
    items: [],
    imagen_cotizacion: "",
    ofertas: [],
  });
  const [newItem, setNewItem] = useState({
    descripcion: "",
    cantidad: "",
    unidad: "Unidad",
    valor_unitario: "",
  });
  const [newOferta, setNewOferta] = useState({
    documento: "",
    proveedor_nombre: "",
    proveedor_id: "",
    proveedor_tipo: "",
    valor_ofertado: "",
    calificacion: "",
    cumple_requisitos: true,
    observaciones: "",
  });
  const [buscandoProveedor, setBuscandoProveedor] = useState(false);
  const [evaluacionDialogOpen, setEvaluacionDialogOpen] = useState(false);
  const [buscarProveedorDialogOpen, setBuscarProveedorDialogOpen] = useState(false);
  const [busquedaProveedorTerm, setBusquedaProveedorTerm] = useState("");
  const [editingProceso, setEditingProceso] = useState(null);
  const [modoCotizacion, setModoCotizacion] = useState("digitar"); // "digitar" o "imagen"

  // Combinar proveedores naturales y jurídicos para búsqueda
  const todosProveedores = [
    ...proveedoresNaturales.map(p => ({
      ...p,
      tipo: 'natural',
      nombre_completo: `${p.nombres} ${p.apellidos}`,
      documento_display: p.cedula
    })),
    ...proveedoresJuridicos.map(p => ({
      ...p,
      tipo: 'juridica', 
      nombre_completo: p.razon_social,
      documento_display: p.identificacion
    }))
  ];

  const proveedoresFiltrados = todosProveedores.filter(p => 
    p.nombre_completo.toLowerCase().includes(busquedaProveedorTerm.toLowerCase()) ||
    p.documento_display.toLowerCase().includes(busquedaProveedorTerm.toLowerCase())
  );

  const handleSelectProveedor = (proveedor) => {
    setNewOferta({
      ...newOferta,
      documento: proveedor.documento_display,
      proveedor_nombre: proveedor.nombre_completo,
      proveedor_id: proveedor.id,
      proveedor_tipo: proveedor.tipo,
    });
    setBuscarProveedorDialogOpen(false);
    setBusquedaProveedorTerm("");
    toast.success(`Proveedor seleccionado: ${proveedor.nombre_completo}`);
  };

  useEffect(() => {
    if (api && typeof api.get === 'function') {
      fetchData();
    }
  }, [api]);

  const fetchData = async () => {
    try {
      const [procesosRes, entidadesRes, vigenciasRes, naturalesRes, juridicosRes] = await Promise.all([
        api.get("/procesos"),
        api.get("/entidades"),
        api.get("/vigencias"),
        api.get("/personas-naturales"),
        api.get("/personas-juridicas"),
      ]);
      setProcesos(procesosRes.data);
      setEntidades(entidadesRes.data);
      setVigencias(vigenciasRes.data);
      setProveedoresNaturales(naturalesRes.data);
      setProveedoresJuridicos(juridicosRes.data);
    } catch (error) {
      toast.error("Error al cargar datos");
    } finally {
      setLoading(false);
    }
  };

  const handleAddItem = () => {
    if (!newItem.descripcion || !newItem.cantidad || !newItem.valor_unitario) {
      toast.error("Complete todos los campos del ítem");
      return;
    }
    const item = {
      ...newItem,
      cantidad: parseInt(newItem.cantidad),
      valor_unitario: parseFloat(newItem.valor_unitario),
      valor_total: parseInt(newItem.cantidad) * parseFloat(newItem.valor_unitario),
    };
    setFormData({ ...formData, items: [...formData.items, item] });
    setNewItem({ descripcion: "", cantidad: "", unidad: "Unidad", valor_unitario: "" });
  };

  const handleRemoveItem = (index) => {
    const items = formData.items.filter((_, i) => i !== index);
    setFormData({ ...formData, items });
  };

  // Funciones para manejo de ofertas/evaluación
  const buscarProveedor = async (documento) => {
    if (!documento || documento.length < 5) return;
    
    setBuscandoProveedor(true);
    try {
      const response = await api.get(`/proveedores/buscar/${documento}`);
      if (response.data.encontrado) {
        setNewOferta({
          ...newOferta,
          documento: response.data.documento,
          proveedor_nombre: response.data.nombre,
          proveedor_id: response.data.id,
          proveedor_tipo: response.data.tipo,
        });
        toast.success(`Proveedor encontrado: ${response.data.nombre}`);
      } else {
        toast.error("Proveedor no encontrado. Debe registrarlo primero.");
        setNewOferta({
          ...newOferta,
          proveedor_nombre: "",
          proveedor_id: "",
          proveedor_tipo: "",
        });
      }
    } catch (error) {
      toast.error("Error al buscar proveedor");
    } finally {
      setBuscandoProveedor(false);
    }
  };

  const handleAddOferta = () => {
    if (!newOferta.proveedor_id || !newOferta.calificacion) {
      toast.error("Busque un proveedor válido e ingrese la calificación");
      return;
    }
    
    const calificacion = parseFloat(newOferta.calificacion);
    if (calificacion < 0 || calificacion > 100) {
      toast.error("La calificación debe estar entre 0 y 100");
      return;
    }

    const oferta = {
      proveedor_id: newOferta.proveedor_id,
      proveedor_tipo: newOferta.proveedor_tipo,
      proveedor_documento: newOferta.documento,
      proveedor_nombre: newOferta.proveedor_nombre,
      valor_ofertado: parseFloat(newOferta.valor_ofertado) || 0,
      calificacion: calificacion,
      cumple_requisitos: newOferta.cumple_requisitos,
      observaciones: newOferta.observaciones,
    };

    setFormData({ ...formData, ofertas: [...(formData.ofertas || []), oferta] });
    setNewOferta({
      documento: "",
      proveedor_nombre: "",
      proveedor_id: "",
      proveedor_tipo: "",
      valor_ofertado: "",
      calificacion: "",
      cumple_requisitos: true,
      observaciones: "",
    });
    toast.success("Oferta agregada");
  };

  const handleRemoveOferta = (index) => {
    const ofertas = (formData.ofertas || []).filter((_, i) => i !== index);
    setFormData({ ...formData, ofertas });
  };

  const handleOpenEvaluacion = (proceso) => {
    setSelectedProceso(proceso);
    setFormData({
      ...formData,
      ofertas: proceso.ofertas || [],
    });
    setEvaluacionDialogOpen(true);
  };

  const handleSaveOfertas = async () => {
    if (!selectedProceso) return;
    
    try {
      await api.put(`/procesos/${selectedProceso.id}`, {
        ofertas: formData.ofertas,
      });
      toast.success("Ofertas guardadas exitosamente");
      setEvaluacionDialogOpen(false);
      fetchData();
    } catch (error) {
      toast.error("Error al guardar ofertas");
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.vigencia || !formData.entidad_id) {
      toast.error("Seleccione vigencia y entidad");
      return;
    }
    try {
      const data = {
        ...formData,
        valor_presupuestado: parseFloat(formData.valor_presupuestado),
        plazo_dias: parseInt(formData.plazo_dias),
      };
      
      if (editingProceso) {
        // Editar proceso existente
        await api.put(`/procesos/${editingProceso.id}`, data);
        toast.success("Proceso actualizado exitosamente");
      } else {
        // Crear nuevo proceso
        await api.post("/procesos", data);
        toast.success("Proceso creado exitosamente");
      }
      setDialogOpen(false);
      setEditingProceso(null);
      resetForm();
      fetchData();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al guardar proceso");
    }
  };

  const handleEditProceso = (proceso) => {
    setEditingProceso(proceso);
    setFormData({
      vigencia: proceso.vigencia || "",
      entidad_id: proceso.entidad_id || "",
      objeto_contrato: proceso.objeto_contrato || "",
      tipo_contrato: proceso.tipo_contrato || "Suministro",
      valor_presupuestado: proceso.valor_presupuestado?.toString() || "",
      cdp_numero: proceso.cdp_numero || "",
      plazo_dias: proceso.plazo_dias?.toString() || "",
      fecha_apertura: proceso.fecha_apertura || "",
      fecha_cierre: proceso.fecha_cierre || "",
      rubro_presupuestal: proceso.rubro_presupuestal || "2.1.2.02.02.008 Otros bienes transportables",
      fuente_recursos: proceso.fuente_recursos || "Gratuidad",
      items: proceso.items || [],
      imagen_cotizacion: proceso.imagen_cotizacion || "",
      ofertas: proceso.ofertas || [],
    });
    // Determinar el modo según los datos existentes
    if (proceso.imagen_cotizacion) {
      setModoCotizacion("imagen");
    } else {
      setModoCotizacion("digitar");
    }
    setDialogOpen(true);
  };

  const handleImagenCotizacion = (e) => {
    const file = e.target.files[0];
    if (file) {
      if (file.size > 5 * 1024 * 1024) {
        toast.error("La imagen no debe superar 5MB");
        return;
      }
      const reader = new FileReader();
      reader.onloadend = () => {
        setFormData({ ...formData, imagen_cotizacion: reader.result });
        toast.success("Imagen cargada exitosamente");
      };
      reader.readAsDataURL(file);
    }
  };

  const handleRemoveImagenCotizacion = () => {
    setFormData({ ...formData, imagen_cotizacion: "" });
  };

  const handleUpdateEstado = async (procesoId, nuevoEstado) => {
    try {
      await api.put(`/procesos/${procesoId}`, { estado: nuevoEstado });
      toast.success(`Estado actualizado a: ${estadoLabels[nuevoEstado]}`);
      fetchData();
    } catch (error) {
      toast.error("Error al actualizar estado");
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Está seguro de eliminar este proceso?")) {
      try {
        await api.delete(`/procesos/${id}`);
        toast.success("Proceso eliminado");
        fetchData();
      } catch (error) {
        toast.error("Error al eliminar proceso");
      }
    }
  };

  const handleVerFormatos = async (proceso) => {
    setSelectedProceso(proceso);
    setFormatoViewer(null);
    setFormatosDialogOpen(true);
  };

  const handleVerFormato = async (formatoId) => {
    try {
      // Obtener el HTML renderizado del formato
      const response = await api.get(`/procesos/${selectedProceso.id}/formato/${formatoId}/html`, {
        responseType: 'text'
      });
      setFormatoViewer({
        formatoId,
        procesoId: selectedProceso.id,
        htmlContent: response.data
      });
    } catch (error) {
      toast.error("Error al cargar formato");
    }
  };

  const handleDownloadPDF = async (formatoId) => {
    try {
      toast.info("Generando PDF...");
      const response = await api.get(`/procesos/${selectedProceso.id}/formato/${formatoId}/pdf`, {
        responseType: 'blob'
      });
      
      // Crear blob con tipo correcto
      const blob = new Blob([response.data], { type: 'application/pdf' });
      
      // Obtener nombre del archivo del header o usar uno por defecto
      const contentDisposition = response.headers['content-disposition'];
      let filename = `formato_${formatoId}_${selectedProceso.numero_proceso || 'proceso'}.pdf`;
      if (contentDisposition) {
        const filenameMatch = contentDisposition.match(/filename="(.+)"/);
        if (filenameMatch) filename = filenameMatch[1];
      }
      
      // Crear URL y descargar - método compatible con más navegadores
      const url = window.URL.createObjectURL(blob);
      
      // Intentar usar el método de descarga nativo si está disponible
      if (window.navigator && window.navigator.msSaveOrOpenBlob) {
        // Para IE
        window.navigator.msSaveOrOpenBlob(blob, filename);
      } else {
        const link = document.createElement('a');
        link.href = url;
        link.download = filename;
        link.style.display = 'none';
        document.body.appendChild(link);
        link.click();
        
        // Limpiar después de un pequeño delay
        setTimeout(() => {
          document.body.removeChild(link);
          window.URL.revokeObjectURL(url);
        }, 100);
      }
      
      toast.success("PDF descargado exitosamente");
    } catch (error) {
      console.error("Error descargando PDF:", error);
      toast.error("Error al descargar PDF: " + (error.response?.data?.detail || error.message));
    }
  };

  const resetForm = () => {
    setEditingProceso(null);
    setModoCotizacion("digitar");
    setFormData({
      vigencia: "",
      entidad_id: "",
      objeto_contrato: "",
      tipo_contrato: "Suministro",
      valor_presupuestado: "",
      cdp_numero: "",
      plazo_dias: "",
      fecha_apertura: "",
      fecha_cierre: "",
      rubro_presupuestal: "2.1.2.02.02.008 Otros bienes transportables",
      fuente_recursos: "Gratuidad",
      items: [],
      imagen_cotizacion: "",
      ofertas: [],
    });
  };

  const estadoColors = {
    borrador: "bg-yellow-500",
    definitivo: "bg-green-600",
  };

  const estadoLabels = {
    borrador: "Borrador",
    definitivo: "Definitivo",
  };

  const filteredProcesos = procesos.filter(
    (p) =>
      p.numero_proceso?.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.objeto_contrato?.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const formatCurrency = (value) => {
    return formatMoney(value);
  };

  if (!api || typeof api.get !== 'function') {
    return <div className="flex items-center justify-center h-64">Inicializando...</div>;
  }

  return (
    <div className="space-y-6" data-testid="procesos-module">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-800">Procesos de Contratación</h1>
          <p className="text-slate-600">Gestión de procesos y generación de los 24 formatos</p>
        </div>
        <Dialog open={dialogOpen} onOpenChange={(open) => { setDialogOpen(open); if (!open) resetForm(); }}>
          <DialogTrigger asChild>
            <Button data-testid="add-proceso-btn" onClick={() => { setEditingProceso(null); resetForm(); }}>
              <Plus className="w-4 h-4 mr-2" /> Nuevo Proceso
            </Button>
          </DialogTrigger>
          <DialogContent className="max-w-4xl max-h-[90vh] overflow-y-auto">
            <DialogHeader>
              <DialogTitle>{editingProceso ? "Editar Proceso de Contratación" : "Nuevo Proceso de Contratación"}</DialogTitle>
              <DialogDescription>
                {editingProceso ? `Editando proceso: ${editingProceso.numero_proceso}` : "Complete los datos del proceso"}
              </DialogDescription>
            </DialogHeader>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-3 gap-4">
                <div className="space-y-2">
                  <Label>Vigencia *</Label>
                  <Select value={formData.vigencia} onValueChange={(v) => setFormData({ ...formData, vigencia: v })}>
                    <SelectTrigger><SelectValue placeholder="Seleccionar año" /></SelectTrigger>
                    <SelectContent>
                      {vigencias.map((v) => (
                        <SelectItem key={v.id} value={v.anio.toString()}>{v.anio}</SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>
                <div className="space-y-2 col-span-2">
                  <Label>Entidad *</Label>
                  <Select value={formData.entidad_id} onValueChange={(v) => setFormData({ ...formData, entidad_id: v })}>
                    <SelectTrigger><SelectValue placeholder="Seleccionar entidad" /></SelectTrigger>
                    <SelectContent>
                      {entidades.map((e) => (
                        <SelectItem key={e.id} value={e.id}>{e.nombre}</SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>
                <div className="col-span-3 space-y-2">
                  <Label>Objeto del Contrato *</Label>
                  <Textarea
                    value={formData.objeto_contrato}
                    onChange={(e) => setFormData({ ...formData, objeto_contrato: e.target.value })}
                    placeholder="Descripción del objeto a contratar"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Tipo de Contrato</Label>
                  <Select value={formData.tipo_contrato} onValueChange={(v) => setFormData({ ...formData, tipo_contrato: v })}>
                    <SelectTrigger><SelectValue /></SelectTrigger>
                    <SelectContent>
                      <SelectItem value="Suministro">Suministro</SelectItem>
                      <SelectItem value="Prestación de servicios">Prestación de servicios</SelectItem>
                      <SelectItem value="Compraventa">Compraventa</SelectItem>
                      <SelectItem value="Obra">Obra</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <div className="space-y-2">
                  <Label>Valor Presupuestado *</Label>
                  <Input
                    type="number"
                    value={formData.valor_presupuestado}
                    onChange={(e) => setFormData({ ...formData, valor_presupuestado: e.target.value })}
                    placeholder="0"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>CDP Número *</Label>
                  <Input
                    value={formData.cdp_numero}
                    onChange={(e) => setFormData({ ...formData, cdp_numero: e.target.value })}
                    placeholder="Número de CDP"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Plazo (días) *</Label>
                  <Input
                    type="number"
                    value={formData.plazo_dias}
                    onChange={(e) => setFormData({ ...formData, plazo_dias: e.target.value })}
                    placeholder="30"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Fecha Apertura *</Label>
                  <Input
                    type="date"
                    value={formData.fecha_apertura}
                    onChange={(e) => setFormData({ ...formData, fecha_apertura: e.target.value })}
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Fecha Cierre *</Label>
                  <Input
                    type="date"
                    value={formData.fecha_cierre}
                    onChange={(e) => setFormData({ ...formData, fecha_cierre: e.target.value })}
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Rubro Presupuestal</Label>
                  <Input
                    value={formData.rubro_presupuestal}
                    onChange={(e) => setFormData({ ...formData, rubro_presupuestal: e.target.value })}
                  />
                </div>
                <div className="space-y-2">
                  <Label>Fuente de Recursos</Label>
                  <Select value={formData.fuente_recursos} onValueChange={(v) => setFormData({ ...formData, fuente_recursos: v })}>
                    <SelectTrigger><SelectValue /></SelectTrigger>
                    <SelectContent>
                      <SelectItem value="Gratuidad">Gratuidad</SelectItem>
                      <SelectItem value="SGP">SGP</SelectItem>
                      <SelectItem value="Recursos propios">Recursos propios</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
              </div>

              <Separator />
              <div>
                <div className="flex justify-between items-center mb-4">
                  <Label className="text-lg font-semibold">Detalle de Cotización</Label>
                  <div className="flex gap-2">
                    <Button
                      type="button"
                      variant={modoCotizacion === "digitar" ? "default" : "outline"}
                      size="sm"
                      onClick={() => setModoCotizacion("digitar")}
                    >
                      <Edit className="w-4 h-4 mr-1" /> Digitar Ítems
                    </Button>
                    <Button
                      type="button"
                      variant={modoCotizacion === "imagen" ? "default" : "outline"}
                      size="sm"
                      onClick={() => setModoCotizacion("imagen")}
                    >
                      <Upload className="w-4 h-4 mr-1" /> Cargar Imagen
                    </Button>
                  </div>
                </div>

                {modoCotizacion === "digitar" ? (
                  <>
                    <p className="text-sm text-slate-500 mb-2">Ingrese los ítems de la cotización uno por uno:</p>
                    <div className="grid grid-cols-5 gap-2 mt-2">
                      <Input
                        placeholder="Descripción"
                        value={newItem.descripcion}
                        onChange={(e) => setNewItem({ ...newItem, descripcion: e.target.value })}
                      />
                      <Input
                        type="number"
                        placeholder="Cantidad"
                        value={newItem.cantidad}
                        onChange={(e) => setNewItem({ ...newItem, cantidad: e.target.value })}
                      />
                      <Select value={newItem.unidad} onValueChange={(v) => setNewItem({ ...newItem, unidad: v })}>
                        <SelectTrigger><SelectValue /></SelectTrigger>
                        <SelectContent>
                          <SelectItem value="Unidad">Unidad</SelectItem>
                          <SelectItem value="Caja">Caja</SelectItem>
                          <SelectItem value="Paquete">Paquete</SelectItem>
                          <SelectItem value="Resma">Resma</SelectItem>
                          <SelectItem value="Galón">Galón</SelectItem>
                          <SelectItem value="Metro">Metro</SelectItem>
                          <SelectItem value="Kilo">Kilo</SelectItem>
                        </SelectContent>
                      </Select>
                      <Input
                        type="number"
                        placeholder="Valor unitario"
                        value={newItem.valor_unitario}
                        onChange={(e) => setNewItem({ ...newItem, valor_unitario: e.target.value })}
                      />
                      <Button type="button" onClick={handleAddItem} variant="outline">
                        <Plus className="w-4 h-4" />
                      </Button>
                    </div>
                    {formData.items.length > 0 && (
                      <Table className="mt-4">
                        <TableHeader>
                          <TableRow>
                            <TableHead>Descripción</TableHead>
                            <TableHead>Cantidad</TableHead>
                            <TableHead>Unidad</TableHead>
                            <TableHead>V. Unitario</TableHead>
                            <TableHead>V. Total</TableHead>
                            <TableHead></TableHead>
                          </TableRow>
                        </TableHeader>
                        <TableBody>
                          {formData.items.map((item, index) => (
                            <TableRow key={index}>
                              <TableCell>{item.descripcion}</TableCell>
                              <TableCell>{item.cantidad}</TableCell>
                              <TableCell>{item.unidad}</TableCell>
                              <TableCell>{formatCurrency(item.valor_unitario)}</TableCell>
                              <TableCell>{formatCurrency(item.valor_total)}</TableCell>
                              <TableCell>
                                <Button type="button" variant="ghost" size="icon" onClick={() => handleRemoveItem(index)}>
                                  <Trash2 className="w-4 h-4 text-red-500" />
                                </Button>
                              </TableCell>
                            </TableRow>
                          ))}
                          <TableRow>
                            <TableCell colSpan={4} className="text-right font-bold">Total:</TableCell>
                            <TableCell className="font-bold">
                              {formatCurrency(formData.items.reduce((sum, item) => sum + item.valor_total, 0))}
                            </TableCell>
                            <TableCell></TableCell>
                          </TableRow>
                        </TableBody>
                      </Table>
                    )}
                  </>
                ) : (
                  <div className="border-2 border-dashed border-slate-300 rounded-lg p-6">
                    <p className="text-sm text-slate-500 mb-4">
                      Suba una imagen de la cotización cuando tiene muchos ítems (formatos: JPG, PNG, PDF - máx 5MB):
                    </p>
                    {formData.imagen_cotizacion ? (
                      <div className="space-y-4">
                        <div className="relative inline-block">
                          <img 
                            src={formData.imagen_cotizacion} 
                            alt="Cotización" 
                            className="max-h-64 rounded-lg border shadow-sm"
                          />
                          <Button
                            type="button"
                            variant="destructive"
                            size="icon"
                            className="absolute -top-2 -right-2 h-6 w-6"
                            onClick={handleRemoveImagenCotizacion}
                          >
                            <X className="w-4 h-4" />
                          </Button>
                        </div>
                        <p className="text-sm text-green-600 flex items-center gap-1">
                          <CheckCircle className="w-4 h-4" /> Imagen cargada correctamente
                        </p>
                      </div>
                    ) : (
                      <div className="flex flex-col items-center gap-4">
                        <div className="w-16 h-16 bg-slate-100 rounded-full flex items-center justify-center">
                          <Upload className="w-8 h-8 text-slate-400" />
                        </div>
                        <Label
                          htmlFor="imagen-cotizacion"
                          className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-md cursor-pointer hover:bg-blue-700 transition-colors"
                        >
                          <Upload className="w-4 h-4" /> Seleccionar Imagen
                        </Label>
                        <input
                          id="imagen-cotizacion"
                          type="file"
                          accept="image/*,.pdf"
                          onChange={handleImagenCotizacion}
                          className="hidden"
                        />
                        <p className="text-xs text-slate-400">JPG, PNG o PDF hasta 5MB</p>
                      </div>
                    )}
                  </div>
                )}
              </div>

              <DialogFooter>
                <Button type="button" variant="outline" onClick={() => { setDialogOpen(false); resetForm(); }}>
                  Cancelar
                </Button>
                <Button type="submit">
                  {editingProceso ? "Actualizar Proceso" : "Crear Proceso"}
                </Button>
              </DialogFooter>
            </form>
          </DialogContent>
        </Dialog>
      </div>

      <Card>
        <CardHeader>
          <div className="flex items-center gap-4">
            <Search className="w-5 h-5 text-slate-400" />
            <Input
              placeholder="Buscar por número o objeto..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="max-w-sm"
            />
          </div>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="text-center py-8">Cargando...</div>
          ) : filteredProcesos.length === 0 ? (
            <div className="text-center py-8 text-slate-500">
              {searchTerm ? "No se encontraron procesos" : "No hay procesos registrados"}
            </div>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Número</TableHead>
                  <TableHead>Entidad</TableHead>
                  <TableHead>Vigencia</TableHead>
                  <TableHead>Objeto</TableHead>
                  <TableHead>Valor</TableHead>
                  <TableHead>Estado</TableHead>
                  <TableHead>Formatos</TableHead>
                  <TableHead className="text-right">Acciones</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {filteredProcesos.map((proceso) => {
                  const entidadProceso = entidades.find(e => e.id === proceso.entidad_id);
                  return (
                  <TableRow key={proceso.id}>
                    <TableCell className="font-medium">{proceso.numero_proceso}</TableCell>
                    <TableCell className="max-w-[200px]">
                      <div className="truncate font-medium text-blue-700" title={entidadProceso?.nombre || 'Sin entidad'}>
                        {entidadProceso?.nombre || 'Sin entidad'}
                      </div>
                      <div className="text-xs text-slate-500">{entidadProceso?.nit || ''}</div>
                    </TableCell>
                    <TableCell>{proceso.vigencia}</TableCell>
                    <TableCell className="max-w-xs truncate">{proceso.objeto_contrato}</TableCell>
                    <TableCell>{formatCurrency(proceso.valor_presupuestado)}</TableCell>
                    <TableCell>
                      <Badge className={`${estadoColors[proceso.estado]} text-white`}>
                        {estadoLabels[proceso.estado]}
                      </Badge>
                    </TableCell>
                    <TableCell>
                      <div className="flex gap-1">
                        <Button variant="outline" size="sm" onClick={() => handleVerFormatos(proceso)}>
                          <FileText className="w-4 h-4 mr-1" /> 24 Formatos
                        </Button>
                        <Button variant="outline" size="sm" onClick={() => handleOpenEvaluacion(proceso)} title="Evaluar Ofertas">
                          <CheckCircle className="w-4 h-4" />
                        </Button>
                      </div>
                    </TableCell>
                    <TableCell className="text-right">
                      <div className="flex items-center justify-end gap-1">
                        {proceso.estado === "borrador" && (
                          <Button variant="ghost" size="icon" onClick={() => handleEditProceso(proceso)} title="Editar proceso">
                            <Edit className="w-4 h-4 text-blue-500" />
                          </Button>
                        )}
                        <Select onValueChange={(v) => handleUpdateEstado(proceso.id, v)}>
                          <SelectTrigger className="w-[130px]">
                            <SelectValue placeholder="Cambiar estado" />
                          </SelectTrigger>
                          <SelectContent>
                            <SelectItem value="borrador">Borrador</SelectItem>
                            <SelectItem value="definitivo">Definitivo</SelectItem>
                          </SelectContent>
                        </Select>
                        <Button variant="ghost" size="icon" onClick={() => handleDelete(proceso.id)}>
                          <Trash2 className="w-4 h-4 text-red-500" />
                        </Button>
                      </div>
                    </TableCell>
                  </TableRow>
                  );
                })}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>

      {/* Dialog para ver los 24 formatos */}
      <Dialog open={formatosDialogOpen} onOpenChange={setFormatosDialogOpen}>
        <DialogContent className="max-w-6xl max-h-[90vh]">
          <DialogHeader>
            <DialogTitle>Formatos del Proceso {selectedProceso?.numero_proceso}</DialogTitle>
            <DialogDescription>{selectedProceso?.objeto_contrato}</DialogDescription>
          </DialogHeader>
          <div className="grid grid-cols-2 gap-4">
            <div>
              <h3 className="font-semibold mb-2">24 Formatos Disponibles</h3>
              <ScrollArea className="h-[500px] border rounded-lg p-2">
                <FormatosLista 
                  api={api} 
                  procesoId={selectedProceso?.id} 
                  estado={selectedProceso?.estado}
                  onSelectFormato={handleVerFormato}
                  onDownloadPDF={handleDownloadPDF}
                />
              </ScrollArea>
            </div>
            <div>
              <h3 className="font-semibold mb-2 flex justify-between items-center">
                <span>Vista Previa</span>
                {formatoViewer && (
                  <Button 
                    size="sm" 
                    onClick={() => handleDownloadPDF(formatoViewer.formatoId)}
                    className="bg-red-600 hover:bg-red-700"
                  >
                    <Download className="w-4 h-4 mr-1" /> Descargar PDF
                  </Button>
                )}
              </h3>
              <ScrollArea className="h-[500px] border rounded-lg bg-white">
                {formatoViewer ? (
                  <FormatoViewer formato={formatoViewer} />
                ) : (
                  <div className="text-center text-slate-400 py-20">
                    Seleccione un formato para ver su contenido
                  </div>
                )}
              </ScrollArea>
            </div>
          </div>
        </DialogContent>
      </Dialog>

      {/* Dialog para Evaluación de Ofertas */}
      <Dialog open={evaluacionDialogOpen} onOpenChange={setEvaluacionDialogOpen}>
        <DialogContent className="max-w-4xl max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle>Evaluación de Ofertas</DialogTitle>
            <DialogDescription>
              Proceso: {selectedProceso?.numero_proceso} - {selectedProceso?.objeto_contrato}
            </DialogDescription>
          </DialogHeader>

          <div className="space-y-4">
            {/* Formulario para agregar oferta */}
            <Card>
              <CardHeader className="py-3">
                <CardTitle className="text-sm">Agregar Nueva Oferta</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-2">
                    <Label>Documento del Proveedor</Label>
                    <div className="flex gap-2">
                      <Input
                        placeholder="Cédula o NIT"
                        value={newOferta.documento}
                        onChange={(e) => setNewOferta({ ...newOferta, documento: e.target.value })}
                        onBlur={(e) => buscarProveedor(e.target.value)}
                      />
                      <Button 
                        type="button" 
                        variant="outline" 
                        onClick={() => buscarProveedor(newOferta.documento)}
                        disabled={buscandoProveedor}
                        title="Buscar por documento"
                      >
                        <Search className="w-4 h-4" />
                      </Button>
                      <Button 
                        type="button" 
                        variant="outline"
                        className="bg-blue-50 border-blue-300 hover:bg-blue-100"
                        onClick={() => setBuscarProveedorDialogOpen(true)}
                        title="Buscar proveedor en la base de datos"
                      >
                        <Users className="w-4 h-4" />
                      </Button>
                    </div>
                    <p className="text-xs text-slate-500">Use el ícono de personas para buscar sin documento</p>
                  </div>
                  <div className="space-y-2">
                    <Label>Nombre del Proveedor</Label>
                    <Input
                      value={newOferta.proveedor_nombre}
                      disabled
                      placeholder="Se autocompleta al buscar"
                      className="bg-slate-50"
                    />
                  </div>
                </div>
                <div className="grid grid-cols-3 gap-4">
                  <div className="space-y-2">
                    <Label>Valor Ofertado ($)</Label>
                    <Input
                      type="number"
                      placeholder="0"
                      value={newOferta.valor_ofertado}
                      onChange={(e) => setNewOferta({ ...newOferta, valor_ofertado: e.target.value })}
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>Calificación (%)</Label>
                    <Input
                      type="number"
                      min="0"
                      max="100"
                      placeholder="0-100"
                      value={newOferta.calificacion}
                      onChange={(e) => setNewOferta({ ...newOferta, calificacion: e.target.value })}
                    />
                  </div>
                  <div className="space-y-2">
                    <Label>¿Cumple Requisitos?</Label>
                    <Select 
                      value={newOferta.cumple_requisitos ? "si" : "no"}
                      onValueChange={(v) => setNewOferta({ ...newOferta, cumple_requisitos: v === "si" })}
                    >
                      <SelectTrigger>
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        <SelectItem value="si">Sí</SelectItem>
                        <SelectItem value="no">No</SelectItem>
                      </SelectContent>
                    </Select>
                  </div>
                </div>
                <div className="space-y-2">
                  <Label>Observaciones</Label>
                  <Textarea
                    placeholder="Observaciones adicionales..."
                    value={newOferta.observaciones}
                    onChange={(e) => setNewOferta({ ...newOferta, observaciones: e.target.value })}
                  />
                </div>
                <Button type="button" onClick={handleAddOferta} disabled={!newOferta.proveedor_id}>
                  <Plus className="w-4 h-4 mr-2" /> Agregar Oferta
                </Button>
              </CardContent>
            </Card>

            {/* Lista de ofertas */}
            <Card>
              <CardHeader className="py-3">
                <CardTitle className="text-sm">Ofertas Registradas ({(formData.ofertas || []).length})</CardTitle>
              </CardHeader>
              <CardContent>
                {(formData.ofertas || []).length === 0 ? (
                  <p className="text-center text-slate-500 py-4">No hay ofertas registradas</p>
                ) : (
                  <Table>
                    <TableHeader>
                      <TableRow>
                        <TableHead>Proveedor</TableHead>
                        <TableHead>Documento</TableHead>
                        <TableHead>Valor Ofertado</TableHead>
                        <TableHead>Calificación</TableHead>
                        <TableHead>Cumple</TableHead>
                        <TableHead></TableHead>
                      </TableRow>
                    </TableHeader>
                    <TableBody>
                      {(formData.ofertas || []).map((oferta, index) => (
                        <TableRow key={index}>
                          <TableCell className="font-medium">{oferta.proveedor_nombre}</TableCell>
                          <TableCell>
                            {oferta.proveedor_tipo === 'natural' 
                              ? formatCedula(oferta.proveedor_documento) 
                              : formatNIT(oferta.proveedor_documento)}
                          </TableCell>
                          <TableCell>{formatMoney(oferta.valor_ofertado)}</TableCell>
                          <TableCell>
                            <Badge variant={oferta.calificacion >= 70 ? "default" : "secondary"}>
                              {oferta.calificacion}%
                            </Badge>
                          </TableCell>
                          <TableCell>
                            <Badge variant={oferta.cumple_requisitos ? "outline" : "destructive"}>
                              {oferta.cumple_requisitos ? "Sí" : "No"}
                            </Badge>
                          </TableCell>
                          <TableCell>
                            <Button variant="ghost" size="icon" onClick={() => handleRemoveOferta(index)}>
                              <Trash2 className="w-4 h-4 text-red-500" />
                            </Button>
                          </TableCell>
                        </TableRow>
                      ))}
                    </TableBody>
                  </Table>
                )}
              </CardContent>
            </Card>
          </div>

          <DialogFooter>
            <Button variant="outline" onClick={() => setEvaluacionDialogOpen(false)}>
              Cancelar
            </Button>
            <Button onClick={handleSaveOfertas}>
              <Save className="w-4 h-4 mr-2" /> Guardar Ofertas
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      {/* Dialog para Buscar Proveedor en Base de Datos */}
      <Dialog open={buscarProveedorDialogOpen} onOpenChange={setBuscarProveedorDialogOpen}>
        <DialogContent className="max-w-2xl max-h-[80vh]">
          <DialogHeader>
            <DialogTitle>Buscar Proveedor</DialogTitle>
            <DialogDescription>
              Busque por nombre, razón social, cédula o NIT
            </DialogDescription>
          </DialogHeader>
          
          <div className="space-y-4">
            <div className="flex gap-2">
              <Input
                placeholder="Escriba para buscar..."
                value={busquedaProveedorTerm}
                onChange={(e) => setBusquedaProveedorTerm(e.target.value)}
                className="flex-1"
                autoFocus
              />
              <Button variant="outline" onClick={() => setBusquedaProveedorTerm("")}>
                Limpiar
              </Button>
            </div>
            
            <div className="border rounded-lg max-h-[400px] overflow-y-auto">
              {proveedoresFiltrados.length === 0 ? (
                <div className="p-8 text-center text-slate-500">
                  {busquedaProveedorTerm ? "No se encontraron proveedores" : "Escriba para buscar proveedores"}
                </div>
              ) : (
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Tipo</TableHead>
                      <TableHead>Documento</TableHead>
                      <TableHead>Nombre / Razón Social</TableHead>
                      <TableHead></TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {proveedoresFiltrados.map((proveedor) => (
                      <TableRow 
                        key={proveedor.id} 
                        className="cursor-pointer hover:bg-slate-100"
                        onClick={() => handleSelectProveedor(proveedor)}
                      >
                        <TableCell>
                          <Badge variant={proveedor.tipo === 'natural' ? 'outline' : 'secondary'}>
                            {proveedor.tipo === 'natural' ? 'Natural' : 'Jurídica'}
                          </Badge>
                        </TableCell>
                        <TableCell className="font-mono">
                          {proveedor.tipo === 'natural' 
                            ? formatCedula(proveedor.documento_display)
                            : formatNIT(proveedor.documento_display)}
                        </TableCell>
                        <TableCell className="font-medium">{proveedor.nombre_completo}</TableCell>
                        <TableCell>
                          <Button size="sm" variant="ghost" onClick={() => handleSelectProveedor(proveedor)}>
                            Seleccionar
                          </Button>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              )}
            </div>
            
            <div className="text-sm text-slate-500">
              Mostrando {proveedoresFiltrados.length} de {todosProveedores.length} proveedores
            </div>
          </div>
          
          <DialogFooter>
            <Button variant="outline" onClick={() => {
              setBuscarProveedorDialogOpen(false);
              setBusquedaProveedorTerm("");
            }}>
              Cerrar
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  );
};

// Componente para listar los 24 formatos
const FormatosLista = ({ api, procesoId, estado, onSelectFormato, onDownloadPDF }) => {
  const [formatos, setFormatos] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (procesoId && api) {
      fetchFormatos();
    }
  }, [procesoId, api]);

  const fetchFormatos = async () => {
    try {
      const response = await api.get(`/procesos/${procesoId}/formatos`);
      setFormatos(response.data.formatos || []);
    } catch (error) {
      console.error("Error fetching formatos:", error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-4">Cargando formatos...</div>;

  return (
    <div className="space-y-1">
      {formatos.map((formato) => (
        <div
          key={formato.id}
          className={`flex items-center justify-between p-2 rounded-lg transition-colors
            ${formato.disponible 
              ? 'hover:bg-blue-50' 
              : 'opacity-50 bg-slate-50'}`}
        >
          <button
            onClick={() => formato.disponible && onSelectFormato(formato.id)}
            disabled={!formato.disponible}
            className={`flex-1 flex items-center gap-2 text-left ${formato.disponible ? 'cursor-pointer' : 'cursor-not-allowed'}`}
          >
            <span className="w-8 h-8 flex items-center justify-center bg-blue-100 text-blue-700 rounded-full text-xs font-bold">
              {formato.id}
            </span>
            <span className="text-sm flex-1">{formato.nombre}</span>
          </button>
          <div className="flex items-center gap-1">
            {formato.disponible ? (
              <>
                <Button
                  variant="ghost"
                  size="icon"
                  className="h-7 w-7"
                  onClick={() => onSelectFormato(formato.id)}
                  title="Ver formato"
                >
                  <Eye className="w-4 h-4 text-blue-600" />
                </Button>
                <Button
                  variant="ghost"
                  size="icon"
                  className="h-7 w-7"
                  onClick={() => onDownloadPDF(formato.id)}
                  title="Descargar PDF"
                >
                  <Download className="w-4 h-4 text-red-600" />
                </Button>
              </>
            ) : (
              <Clock className="w-4 h-4 text-slate-300" />
            )}
          </div>
        </div>
      ))}
    </div>
  );
};

// Componente para visualizar un formato con HTML renderizado
const FormatoViewer = ({ formato }) => {
  if (!formato || !formato.htmlContent) {
    return <div className="text-center text-slate-400">Sin contenido</div>;
  }

  return (
    <div className="formato-preview">
      <iframe
        srcDoc={formato.htmlContent}
        title="Vista previa del formato"
        className="w-full h-[480px] border-0"
        sandbox="allow-same-origin"
      />
    </div>
  );
};

// ==================== PLANTILLAS MODULE ====================
const PlantillasModule = ({ api }) => {
  const [plantillas, setPlantillas] = useState([]);
  const [selectedPlantilla, setSelectedPlantilla] = useState(null);
  const [htmlContent, setHtmlContent] = useState("");
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [variables, setVariables] = useState({});
  const [previewHtml, setPreviewHtml] = useState("");

  useEffect(() => {
    fetchPlantillas();
    fetchVariables();
  }, []);

  const fetchPlantillas = async () => {
    try {
      const response = await api.get("/plantillas");
      setPlantillas(response.data);
    } catch (error) {
      toast.error("Error al cargar plantillas");
    } finally {
      setLoading(false);
    }
  };

  const fetchVariables = async () => {
    try {
      const response = await api.get("/plantillas/variables");
      setVariables(response.data);
    } catch (error) {
      console.error("Error loading variables:", error);
    }
  };

  const handleSelectPlantilla = async (plantilla) => {
    try {
      setSelectedPlantilla(plantilla);
      const response = await api.get(`/plantillas/${plantilla.id}`);
      setHtmlContent(response.data.html);
      setPreviewHtml(response.data.html);
    } catch (error) {
      toast.error("Error al cargar plantilla");
    }
  };

  const handleEditorChange = (value) => {
    setHtmlContent(value || "");
  };

  const handlePreview = () => {
    setPreviewHtml(htmlContent);
  };

  const handleSave = async () => {
    if (!selectedPlantilla) return;
    
    setSaving(true);
    try {
      await api.put(`/plantillas/${selectedPlantilla.id}`, {
        html: htmlContent
      });
      toast.success("Plantilla guardada exitosamente");
      fetchPlantillas(); // Refresh list to update "personalizada" status
    } catch (error) {
      toast.error("Error al guardar plantilla");
    } finally {
      setSaving(false);
    }
  };

  const handleRestore = async () => {
    if (!selectedPlantilla) return;
    
    if (!window.confirm("¿Estás seguro de restaurar esta plantilla a su versión original? Se perderán todos los cambios personalizados.")) {
      return;
    }
    
    try {
      await api.delete(`/plantillas/${selectedPlantilla.id}`);
      toast.success("Plantilla restaurada a la versión original");
      // Reload the default template
      const response = await api.get(`/plantillas/${selectedPlantilla.id}`);
      setHtmlContent(response.data.html);
      setPreviewHtml(response.data.html);
      fetchPlantillas();
    } catch (error) {
      toast.error("Error al restaurar plantilla");
    }
  };

  if (loading) {
    return <div className="text-center py-10">Cargando plantillas...</div>;
  }

  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-800">Editor de Plantillas</h1>
          <p className="text-slate-500">Personaliza los 24 formatos de contratación</p>
        </div>
      </div>

      <div className="grid grid-cols-12 gap-4">
        {/* Lista de plantillas */}
        <Card className="col-span-3">
          <CardHeader className="py-3">
            <CardTitle className="text-sm">24 Formatos</CardTitle>
          </CardHeader>
          <CardContent className="p-0">
            <ScrollArea className="h-[600px]">
              <div className="space-y-1 p-2">
                {plantillas.map((plantilla) => (
                  <button
                    key={plantilla.id}
                    onClick={() => handleSelectPlantilla(plantilla)}
                    className={`w-full flex items-center gap-2 p-2 rounded-lg text-left text-sm transition-colors
                      ${selectedPlantilla?.id === plantilla.id 
                        ? 'bg-blue-100 text-blue-700' 
                        : 'hover:bg-slate-100'}`}
                  >
                    <span className="w-7 h-7 flex items-center justify-center bg-slate-200 text-slate-600 rounded-full text-xs font-bold">
                      {plantilla.id}
                    </span>
                    <span className="flex-1 truncate">{plantilla.nombre}</span>
                    {plantilla.personalizada && (
                      <Badge variant="secondary" className="text-xs">Editada</Badge>
                    )}
                  </button>
                ))}
              </div>
            </ScrollArea>
          </CardContent>
        </Card>

        {/* Editor y Preview */}
        <div className="col-span-9 space-y-4">
          {selectedPlantilla ? (
            <>
              {/* Toolbar */}
              <Card>
                <CardContent className="py-3 flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <Code className="w-5 h-5 text-blue-600" />
                    <span className="font-semibold">{selectedPlantilla.codigo} - {selectedPlantilla.nombre}</span>
                    {selectedPlantilla.personalizada && (
                      <Badge variant="outline" className="text-orange-600 border-orange-300">Personalizada</Badge>
                    )}
                  </div>
                  <div className="flex items-center gap-2">
                    <Button variant="outline" size="sm" onClick={handlePreview}>
                      <Eye className="w-4 h-4 mr-1" /> Vista Previa
                    </Button>
                    <Button variant="outline" size="sm" onClick={handleRestore}>
                      <RotateCcw className="w-4 h-4 mr-1" /> Restaurar
                    </Button>
                    <Button size="sm" onClick={handleSave} disabled={saving} className="bg-green-600 hover:bg-green-700">
                      <Save className="w-4 h-4 mr-1" /> {saving ? "Guardando..." : "Guardar"}
                    </Button>
                  </div>
                </CardContent>
              </Card>

              {/* Variables disponibles */}
              <Card>
                <CardContent className="py-2">
                  <details>
                    <summary className="cursor-pointer text-sm font-medium text-slate-600">
                      📋 Variables disponibles (click para expandir)
                    </summary>
                    <div className="mt-2 grid grid-cols-4 gap-4 text-xs">
                      {Object.entries(variables).map(([categoria, vars]) => (
                        <div key={categoria}>
                          <div className="font-semibold text-blue-600 mb-1">{categoria}:</div>
                          <div className="space-y-0.5">
                            {vars.map(v => (
                              <code key={v} className="block bg-slate-100 px-1 rounded">{`{${categoria}.${v}}`}</code>
                            ))}
                          </div>
                        </div>
                      ))}
                    </div>
                  </details>
                </CardContent>
              </Card>

              {/* Editor + Preview side by side */}
              <div className="grid grid-cols-2 gap-4">
                {/* Editor */}
                <Card>
                  <CardHeader className="py-2 border-b">
                    <CardTitle className="text-sm flex items-center gap-2">
                      <Code className="w-4 h-4" /> Editor HTML
                    </CardTitle>
                  </CardHeader>
                  <CardContent className="p-0">
                    <Editor
                      height="450px"
                      language="html"
                      theme="vs-light"
                      value={htmlContent}
                      onChange={handleEditorChange}
                      options={{
                        minimap: { enabled: false },
                        fontSize: 12,
                        wordWrap: "on",
                        lineNumbers: "on",
                        scrollBeyondLastLine: false,
                        automaticLayout: true,
                      }}
                    />
                  </CardContent>
                </Card>

                {/* Preview */}
                <Card>
                  <CardHeader className="py-2 border-b">
                    <CardTitle className="text-sm flex items-center gap-2">
                      <Eye className="w-4 h-4" /> Vista Previa
                    </CardTitle>
                  </CardHeader>
                  <CardContent className="p-0 bg-white">
                    <iframe
                      srcDoc={previewHtml}
                      title="Vista previa"
                      className="w-full h-[450px] border-0"
                      sandbox="allow-same-origin"
                    />
                  </CardContent>
                </Card>
              </div>
            </>
          ) : (
            <Card className="h-[600px] flex items-center justify-center">
              <div className="text-center text-slate-400">
                <Code className="w-16 h-16 mx-auto mb-4 opacity-50" />
                <p className="text-lg">Selecciona una plantilla para editarla</p>
                <p className="text-sm mt-2">Los cambios se guardarán en la base de datos</p>
              </div>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
};

// ==================== USUARIOS MODULE (ADMIN ONLY) ====================
const UsuariosModule = ({ api }) => {
  const [usuarios, setUsuarios] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showDialog, setShowDialog] = useState(false);
  const [editingUser, setEditingUser] = useState(null);
  const [formData, setFormData] = useState({
    email: "",
    password: "",
    nombre: "",
    apellido: "",
    rol: "usuario"
  });

  useEffect(() => {
    fetchUsuarios();
  }, []);

  const fetchUsuarios = async () => {
    try {
      setLoading(true);
      const response = await api.get("/usuarios");
      setUsuarios(response.data);
    } catch (error) {
      toast.error("Error al cargar usuarios");
    } finally {
      setLoading(false);
    }
  };

  const resetForm = () => {
    setFormData({
      email: "",
      password: "",
      nombre: "",
      apellido: "",
      rol: "usuario"
    });
    setEditingUser(null);
  };

  const handleOpenDialog = (user = null) => {
    if (user) {
      setEditingUser(user);
      setFormData({
        email: user.email,
        password: "", // Don't show password
        nombre: user.nombre,
        apellido: user.apellido,
        rol: user.rol
      });
    } else {
      resetForm();
    }
    setShowDialog(true);
  };

  const handleCloseDialog = () => {
    setShowDialog(false);
    resetForm();
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingUser) {
        // Update user
        const updateData = { ...formData };
        if (!updateData.password) {
          delete updateData.password; // Don't update password if empty
        }
        await api.put(`/usuarios/${editingUser.id}`, updateData);
        toast.success("Usuario actualizado exitosamente");
      } else {
        // Create user
        if (!formData.password) {
          toast.error("La contraseña es requerida para nuevos usuarios");
          return;
        }
        await api.post("/usuarios", formData);
        toast.success("Usuario creado exitosamente");
      }
      handleCloseDialog();
      fetchUsuarios();
    } catch (error) {
      const message = error.response?.data?.detail || "Error al guardar usuario";
      toast.error(message);
    }
  };

  const handleDelete = async (userId) => {
    if (!window.confirm("¿Está seguro de eliminar este usuario?")) return;
    
    try {
      await api.delete(`/usuarios/${userId}`);
      toast.success("Usuario eliminado exitosamente");
      fetchUsuarios();
    } catch (error) {
      const message = error.response?.data?.detail || "Error al eliminar usuario";
      toast.error(message);
    }
  };

  const handleToggleActive = async (user) => {
    try {
      await api.put(`/usuarios/${user.id}`, { activo: !user.activo });
      toast.success(user.activo ? "Usuario desactivado" : "Usuario activado");
      fetchUsuarios();
    } catch (error) {
      toast.error("Error al cambiar estado del usuario");
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-800">Gestión de Usuarios</h1>
          <p className="text-slate-600">Administra los usuarios del sistema</p>
        </div>
        <Dialog open={showDialog} onOpenChange={setShowDialog}>
          <DialogTrigger asChild>
            <Button onClick={() => handleOpenDialog()} className="flex items-center gap-2">
              <Plus className="w-4 h-4" />
              Nuevo Usuario
            </Button>
          </DialogTrigger>
          <DialogContent className="max-w-md">
            <DialogHeader>
              <DialogTitle>
                {editingUser ? "Editar Usuario" : "Nuevo Usuario"}
              </DialogTitle>
              <DialogDescription>
                {editingUser 
                  ? "Modifique los datos del usuario. Deje la contraseña vacía para no cambiarla."
                  : "Complete los datos para crear un nuevo usuario"}
              </DialogDescription>
            </DialogHeader>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="nombre">Nombre</Label>
                  <Input
                    id="nombre"
                    value={formData.nombre}
                    onChange={(e) => setFormData({ ...formData, nombre: e.target.value })}
                    placeholder="Juan"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="apellido">Apellido</Label>
                  <Input
                    id="apellido"
                    value={formData.apellido}
                    onChange={(e) => setFormData({ ...formData, apellido: e.target.value })}
                    placeholder="Pérez"
                    required
                  />
                </div>
              </div>
              
              <div className="space-y-2">
                <Label htmlFor="email">Correo Electrónico</Label>
                <Input
                  id="email"
                  type="email"
                  value={formData.email}
                  onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                  placeholder="usuario@ejemplo.com"
                  required
                />
              </div>
              
              <div className="space-y-2">
                <Label htmlFor="password">
                  Contraseña {editingUser && "(dejar vacío para mantener)"}
                </Label>
                <Input
                  id="password"
                  type="password"
                  value={formData.password}
                  onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                  placeholder="********"
                  required={!editingUser}
                />
              </div>
              
              <div className="space-y-2">
                <Label htmlFor="rol">Rol</Label>
                <Select
                  value={formData.rol}
                  onValueChange={(value) => setFormData({ ...formData, rol: value })}
                >
                  <SelectTrigger>
                    <SelectValue placeholder="Seleccione un rol" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="usuario">Usuario</SelectItem>
                    <SelectItem value="admin">Administrador</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              
              <DialogFooter>
                <Button type="button" variant="outline" onClick={handleCloseDialog}>
                  Cancelar
                </Button>
                <Button type="submit">
                  {editingUser ? "Guardar Cambios" : "Crear Usuario"}
                </Button>
              </DialogFooter>
            </form>
          </DialogContent>
        </Dialog>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Users className="w-5 h-5" />
            Lista de Usuarios
          </CardTitle>
          <CardDescription>
            {usuarios.length} usuario(s) registrado(s)
          </CardDescription>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="text-center py-10">Cargando usuarios...</div>
          ) : usuarios.length === 0 ? (
            <div className="text-center py-10 text-slate-500">
              No hay usuarios registrados
            </div>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Usuario</TableHead>
                  <TableHead>Email</TableHead>
                  <TableHead>Rol</TableHead>
                  <TableHead>Estado</TableHead>
                  <TableHead className="text-right">Acciones</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {usuarios.map((user) => (
                  <TableRow key={user.id}>
                    <TableCell>
                      <div className="flex items-center gap-3">
                        <div className="w-10 h-10 bg-blue-100 text-blue-700 rounded-full flex items-center justify-center font-bold">
                          {user.nombre?.charAt(0)}{user.apellido?.charAt(0)}
                        </div>
                        <div>
                          <div className="font-medium">{user.nombre} {user.apellido}</div>
                        </div>
                      </div>
                    </TableCell>
                    <TableCell>{user.email}</TableCell>
                    <TableCell>
                      <Badge variant={user.rol === "admin" ? "default" : "secondary"}>
                        {user.rol === "admin" ? "Administrador" : "Usuario"}
                      </Badge>
                    </TableCell>
                    <TableCell>
                      <Badge 
                        variant={user.activo ? "outline" : "destructive"}
                        className={user.activo ? "border-green-500 text-green-600" : ""}
                      >
                        {user.activo ? "Activo" : "Inactivo"}
                      </Badge>
                    </TableCell>
                    <TableCell className="text-right">
                      <div className="flex justify-end gap-2">
                        <Button
                          variant="outline"
                          size="sm"
                          onClick={() => handleToggleActive(user)}
                          title={user.activo ? "Desactivar" : "Activar"}
                        >
                          {user.activo ? (
                            <X className="w-4 h-4 text-orange-500" />
                          ) : (
                            <CheckCircle className="w-4 h-4 text-green-500" />
                          )}
                        </Button>
                        <Button
                          variant="outline"
                          size="sm"
                          onClick={() => handleOpenDialog(user)}
                        >
                          <Edit className="w-4 h-4" />
                        </Button>
                        <Button
                          variant="outline"
                          size="sm"
                          onClick={() => handleDelete(user.id)}
                          className="text-red-500 hover:text-red-700"
                        >
                          <Trash2 className="w-4 h-4" />
                        </Button>
                      </div>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>
    </div>
  );
};
