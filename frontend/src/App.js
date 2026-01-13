import { useState, useEffect, createContext, useContext } from "react";
import "@/App.css";
import axios from "axios";
import { Toaster, toast } from "sonner";
import {
  Building2,
  Users,
  FileText,
  LayoutDashboard,
  LogOut,
  Plus,
  Edit,
  Trash2,
  Eye,
  ChevronRight,
  Download,
  Search,
  Menu,
  X,
  CheckCircle,
  Clock,
  AlertCircle,
  FileCheck,
  Briefcase,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger, DialogFooter } from "@/components/ui/dialog";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Textarea } from "@/components/ui/textarea";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Separator } from "@/components/ui/separator";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Auth Context
const AuthContext = createContext(null);

const useAuth = () => useContext(AuthContext);

// Create axios instance with auth
const createAuthAxios = (credentials) => {
  const instance = axios.create({
    baseURL: API,
    auth: credentials,
  });
  return instance;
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
      const response = await axios.post(`${API}/auth/login`, {}, {
        auth: { username, password }
      });
      if (response.data.message === "Login exitoso") {
        onLogin({ username, password });
        toast.success("Bienvenido al Sistema de Contratación Pública");
      }
    } catch (error) {
      toast.error("Credenciales inválidas");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-900 via-blue-800 to-indigo-900 flex items-center justify-center p-4">
      <Card className="w-full max-w-md">
        <CardHeader className="text-center">
          <div className="mx-auto mb-4 w-16 h-16 bg-blue-600 rounded-full flex items-center justify-center">
            <FileText className="w-8 h-8 text-white" />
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
const Sidebar = ({ activeSection, setActiveSection, onLogout }) => {
  const [collapsed, setCollapsed] = useState(false);

  const menuItems = [
    { id: "dashboard", label: "Dashboard", icon: LayoutDashboard },
    { id: "entidades", label: "Entidades", icon: Building2 },
    { id: "proveedores", label: "Proveedores", icon: Users },
    { id: "procesos", label: "Procesos", icon: FileText },
  ];

  return (
    <div className={`bg-slate-900 text-white h-screen transition-all duration-300 ${collapsed ? 'w-16' : 'w-64'} flex flex-col`}>
      <div className="p-4 flex items-center justify-between border-b border-slate-700">
        {!collapsed && (
          <div className="flex items-center gap-2">
            <FileText className="w-6 h-6 text-blue-400" />
            <span className="font-bold text-sm">Contratación</span>
          </div>
        )}
        <Button variant="ghost" size="icon" onClick={() => setCollapsed(!collapsed)} className="text-white hover:bg-slate-800">
          {collapsed ? <Menu className="w-4 h-4" /> : <X className="w-4 h-4" />}
        </Button>
      </div>
      
      <nav className="flex-1 p-2">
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

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await api.get("/dashboard/stats");
      setStats(response.data);
    } catch (error) {
      toast.error("Error al cargar estadísticas");
    } finally {
      setLoading(false);
    }
  };

  const estadoColors = {
    borrador: "bg-gray-500",
    publicado: "bg-blue-500",
    en_evaluacion: "bg-yellow-500",
    adjudicado: "bg-purple-500",
    en_ejecucion: "bg-orange-500",
    finalizado: "bg-green-500",
    liquidado: "bg-emerald-700",
  };

  const estadoLabels = {
    borrador: "Borrador",
    publicado: "Publicado",
    en_evaluacion: "En Evaluación",
    adjudicado: "Adjudicado",
    en_ejecucion: "En Ejecución",
    finalizado: "Finalizado",
    liquidado: "Liquidado",
  };

  if (loading) {
    return <div className="flex items-center justify-center h-64">Cargando...</div>;
  }

  return (
    <div className="space-y-6" data-testid="dashboard">
      <div>
        <h1 className="text-3xl font-bold text-slate-800">Dashboard</h1>
        <p className="text-slate-600">Resumen del sistema de contratación pública</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Entidades</CardTitle>
            <Building2 className="w-5 h-5 text-blue-600" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{stats?.entidades || 0}</div>
            <p className="text-xs text-slate-500">Instituciones registradas</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Proveedores</CardTitle>
            <Users className="w-5 h-5 text-green-600" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{stats?.proveedores || 0}</div>
            <p className="text-xs text-slate-500">Proveedores registrados</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Procesos</CardTitle>
            <FileText className="w-5 h-5 text-purple-600" />
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{stats?.procesos || 0}</div>
            <p className="text-xs text-slate-500">Procesos de contratación</p>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Procesos por Estado</CardTitle>
          <CardDescription>Distribución de procesos según su estado actual</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-7 gap-4">
            {stats?.procesos_por_estado && Object.entries(stats.procesos_por_estado).map(([estado, count]) => (
              <div key={estado} className="text-center p-4 rounded-lg bg-slate-50">
                <div className={`w-3 h-3 rounded-full ${estadoColors[estado]} mx-auto mb-2`} />
                <div className="text-2xl font-bold">{count}</div>
                <div className="text-xs text-slate-600">{estadoLabels[estado]}</div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

// ==================== ENTIDADES COMPONENT ====================
const EntidadesModule = ({ api }) => {
  const [entidades, setEntidades] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingEntidad, setEditingEntidad] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [formData, setFormData] = useState({
    nombre: "",
    nit: "",
    codigo_dane: "",
    direccion: "",
    municipio: "",
    departamento: "",
    telefono: "",
    correo: "",
    rector_nombre: "",
    rector_cedula: "",
  });

  useEffect(() => {
    fetchEntidades();
  }, []);

  const fetchEntidades = async () => {
    try {
      const response = await api.get("/entidades");
      setEntidades(response.data);
    } catch (error) {
      toast.error("Error al cargar entidades");
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingEntidad) {
        await api.put(`/entidades/${editingEntidad.id}`, formData);
        toast.success("Entidad actualizada exitosamente");
      } else {
        await api.post("/entidades", formData);
        toast.success("Entidad creada exitosamente");
      }
      setDialogOpen(false);
      resetForm();
      fetchEntidades();
    } catch (error) {
      toast.error("Error al guardar entidad");
    }
  };

  const handleEdit = (entidad) => {
    setEditingEntidad(entidad);
    setFormData({
      nombre: entidad.nombre || "",
      nit: entidad.nit || "",
      codigo_dane: entidad.codigo_dane || "",
      direccion: entidad.direccion || "",
      municipio: entidad.municipio || "",
      departamento: entidad.departamento || "",
      telefono: entidad.telefono || "",
      correo: entidad.correo || "",
      rector_nombre: entidad.rector_nombre || "",
      rector_cedula: entidad.rector_cedula || "",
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
      codigo_dane: "",
      direccion: "",
      municipio: "",
      departamento: "",
      telefono: "",
      correo: "",
      rector_nombre: "",
      rector_cedula: "",
    });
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
                <div className="space-y-2">
                  <Label>Nombre de la Institución *</Label>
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
                    value={formData.nit}
                    onChange={(e) => setFormData({ ...formData, nit: e.target.value })}
                    placeholder="000.000.000-0"
                    required
                    data-testid="entidad-nit"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Código DANE</Label>
                  <Input
                    value={formData.codigo_dane}
                    onChange={(e) => setFormData({ ...formData, codigo_dane: e.target.value })}
                    placeholder="000000000000"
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
                  />
                </div>
                <div className="col-span-2 space-y-2">
                  <Label>Dirección *</Label>
                  <Input
                    value={formData.direccion}
                    onChange={(e) => setFormData({ ...formData, direccion: e.target.value })}
                    placeholder="Calle 00 # 00-00"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Municipio *</Label>
                  <Input
                    value={formData.municipio}
                    onChange={(e) => setFormData({ ...formData, municipio: e.target.value })}
                    placeholder="Municipio"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Departamento *</Label>
                  <Input
                    value={formData.departamento}
                    onChange={(e) => setFormData({ ...formData, departamento: e.target.value })}
                    placeholder="Departamento"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Teléfono</Label>
                  <Input
                    value={formData.telefono}
                    onChange={(e) => setFormData({ ...formData, telefono: e.target.value })}
                    placeholder="000 000 0000"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Nombre del Rector *</Label>
                  <Input
                    value={formData.rector_nombre}
                    onChange={(e) => setFormData({ ...formData, rector_nombre: e.target.value })}
                    placeholder="Nombre completo"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Cédula del Rector *</Label>
                  <Input
                    value={formData.rector_cedula}
                    onChange={(e) => setFormData({ ...formData, rector_cedula: e.target.value })}
                    placeholder="00.000.000"
                    required
                  />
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
                    <TableCell className="font-medium">{entidad.nombre}</TableCell>
                    <TableCell>{entidad.nit}</TableCell>
                    <TableCell>{entidad.municipio}, {entidad.departamento}</TableCell>
                    <TableCell>{entidad.rector_nombre}</TableCell>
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

// ==================== PROVEEDORES COMPONENT ====================
const ProveedoresModule = ({ api }) => {
  const [proveedores, setProveedores] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingProveedor, setEditingProveedor] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");
  const [formData, setFormData] = useState({
    tipo_persona: "juridica",
    razon_social: "",
    nit: "",
    representante_legal: "",
    cedula_representante: "",
    direccion: "",
    municipio: "",
    departamento: "",
    telefono: "",
    correo: "",
    actividad_economica: "",
    banco: "",
    tipo_cuenta: "",
    numero_cuenta: "",
  });

  useEffect(() => {
    fetchProveedores();
  }, []);

  const fetchProveedores = async () => {
    try {
      const response = await api.get("/proveedores");
      setProveedores(response.data);
    } catch (error) {
      toast.error("Error al cargar proveedores");
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (editingProveedor) {
        await api.put(`/proveedores/${editingProveedor.id}`, formData);
        toast.success("Proveedor actualizado exitosamente");
      } else {
        await api.post("/proveedores", formData);
        toast.success("Proveedor creado exitosamente");
      }
      setDialogOpen(false);
      resetForm();
      fetchProveedores();
    } catch (error) {
      toast.error("Error al guardar proveedor");
    }
  };

  const handleEdit = (proveedor) => {
    setEditingProveedor(proveedor);
    setFormData({
      tipo_persona: proveedor.tipo_persona || "juridica",
      razon_social: proveedor.razon_social || "",
      nit: proveedor.nit || "",
      representante_legal: proveedor.representante_legal || "",
      cedula_representante: proveedor.cedula_representante || "",
      direccion: proveedor.direccion || "",
      municipio: proveedor.municipio || "",
      departamento: proveedor.departamento || "",
      telefono: proveedor.telefono || "",
      correo: proveedor.correo || "",
      actividad_economica: proveedor.actividad_economica || "",
      banco: proveedor.banco || "",
      tipo_cuenta: proveedor.tipo_cuenta || "",
      numero_cuenta: proveedor.numero_cuenta || "",
    });
    setDialogOpen(true);
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Está seguro de eliminar este proveedor?")) {
      try {
        await api.delete(`/proveedores/${id}`);
        toast.success("Proveedor eliminado exitosamente");
        fetchProveedores();
      } catch (error) {
        toast.error("Error al eliminar proveedor");
      }
    }
  };

  const resetForm = () => {
    setEditingProveedor(null);
    setFormData({
      tipo_persona: "juridica",
      razon_social: "",
      nit: "",
      representante_legal: "",
      cedula_representante: "",
      direccion: "",
      municipio: "",
      departamento: "",
      telefono: "",
      correo: "",
      actividad_economica: "",
      banco: "",
      tipo_cuenta: "",
      numero_cuenta: "",
    });
  };

  const filteredProveedores = proveedores.filter(
    (p) =>
      p.razon_social.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.nit.includes(searchTerm)
  );

  return (
    <div className="space-y-6" data-testid="proveedores-module">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-800">Proveedores</h1>
          <p className="text-slate-600">Gestión de proveedores y contratistas</p>
        </div>
        <Dialog open={dialogOpen} onOpenChange={(open) => { setDialogOpen(open); if (!open) resetForm(); }}>
          <DialogTrigger asChild>
            <Button data-testid="add-proveedor-btn">
              <Plus className="w-4 h-4 mr-2" /> Nuevo Proveedor
            </Button>
          </DialogTrigger>
          <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
            <DialogHeader>
              <DialogTitle>{editingProveedor ? "Editar Proveedor" : "Nuevo Proveedor"}</DialogTitle>
              <DialogDescription>Complete los datos del proveedor o contratista</DialogDescription>
            </DialogHeader>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label>Tipo de Persona *</Label>
                  <Select value={formData.tipo_persona} onValueChange={(v) => setFormData({ ...formData, tipo_persona: v })}>
                    <SelectTrigger>
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="natural">Persona Natural</SelectItem>
                      <SelectItem value="juridica">Persona Jurídica</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <div className="space-y-2">
                  <Label>NIT / Cédula *</Label>
                  <Input
                    value={formData.nit}
                    onChange={(e) => setFormData({ ...formData, nit: e.target.value })}
                    placeholder="000.000.000-0"
                    required
                    data-testid="proveedor-nit"
                  />
                </div>
                <div className="col-span-2 space-y-2">
                  <Label>Razón Social / Nombre *</Label>
                  <Input
                    value={formData.razon_social}
                    onChange={(e) => setFormData({ ...formData, razon_social: e.target.value })}
                    placeholder="Nombre o razón social"
                    required
                    data-testid="proveedor-razon-social"
                  />
                </div>
                {formData.tipo_persona === "juridica" && (
                  <>
                    <div className="space-y-2">
                      <Label>Representante Legal</Label>
                      <Input
                        value={formData.representante_legal}
                        onChange={(e) => setFormData({ ...formData, representante_legal: e.target.value })}
                        placeholder="Nombre completo"
                      />
                    </div>
                    <div className="space-y-2">
                      <Label>Cédula Representante</Label>
                      <Input
                        value={formData.cedula_representante}
                        onChange={(e) => setFormData({ ...formData, cedula_representante: e.target.value })}
                        placeholder="00.000.000"
                      />
                    </div>
                  </>
                )}
                <div className="col-span-2 space-y-2">
                  <Label>Dirección *</Label>
                  <Input
                    value={formData.direccion}
                    onChange={(e) => setFormData({ ...formData, direccion: e.target.value })}
                    placeholder="Dirección completa"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Municipio *</Label>
                  <Input
                    value={formData.municipio}
                    onChange={(e) => setFormData({ ...formData, municipio: e.target.value })}
                    placeholder="Municipio"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Departamento *</Label>
                  <Input
                    value={formData.departamento}
                    onChange={(e) => setFormData({ ...formData, departamento: e.target.value })}
                    placeholder="Departamento"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label>Teléfono</Label>
                  <Input
                    value={formData.telefono}
                    onChange={(e) => setFormData({ ...formData, telefono: e.target.value })}
                    placeholder="000 000 0000"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Correo Electrónico *</Label>
                  <Input
                    type="email"
                    value={formData.correo}
                    onChange={(e) => setFormData({ ...formData, correo: e.target.value })}
                    placeholder="correo@empresa.com"
                    required
                  />
                </div>
                <div className="col-span-2 space-y-2">
                  <Label>Actividad Económica</Label>
                  <Input
                    value={formData.actividad_economica}
                    onChange={(e) => setFormData({ ...formData, actividad_economica: e.target.value })}
                    placeholder="Descripción de actividad económica"
                  />
                </div>
                <Separator className="col-span-2" />
                <div className="col-span-2">
                  <Label className="text-sm font-semibold">Información Bancaria</Label>
                </div>
                <div className="space-y-2">
                  <Label>Banco</Label>
                  <Input
                    value={formData.banco}
                    onChange={(e) => setFormData({ ...formData, banco: e.target.value })}
                    placeholder="Nombre del banco"
                  />
                </div>
                <div className="space-y-2">
                  <Label>Tipo de Cuenta</Label>
                  <Select value={formData.tipo_cuenta} onValueChange={(v) => setFormData({ ...formData, tipo_cuenta: v })}>
                    <SelectTrigger>
                      <SelectValue placeholder="Seleccionar" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="ahorros">Ahorros</SelectItem>
                      <SelectItem value="corriente">Corriente</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
                <div className="col-span-2 space-y-2">
                  <Label>Número de Cuenta</Label>
                  <Input
                    value={formData.numero_cuenta}
                    onChange={(e) => setFormData({ ...formData, numero_cuenta: e.target.value })}
                    placeholder="0000000000"
                  />
                </div>
              </div>
              <DialogFooter>
                <Button type="button" variant="outline" onClick={() => { setDialogOpen(false); resetForm(); }}>
                  Cancelar
                </Button>
                <Button type="submit" data-testid="save-proveedor-btn">
                  {editingProveedor ? "Actualizar" : "Guardar"}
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
              placeholder="Buscar por nombre o NIT..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="max-w-sm"
              data-testid="search-proveedores"
            />
          </div>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="text-center py-8">Cargando...</div>
          ) : filteredProveedores.length === 0 ? (
            <div className="text-center py-8 text-slate-500">
              {searchTerm ? "No se encontraron proveedores" : "No hay proveedores registrados"}
            </div>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Razón Social</TableHead>
                  <TableHead>NIT</TableHead>
                  <TableHead>Tipo</TableHead>
                  <TableHead>Municipio</TableHead>
                  <TableHead>Correo</TableHead>
                  <TableHead className="text-right">Acciones</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {filteredProveedores.map((proveedor) => (
                  <TableRow key={proveedor.id}>
                    <TableCell className="font-medium">{proveedor.razon_social}</TableCell>
                    <TableCell>{proveedor.nit}</TableCell>
                    <TableCell>
                      <Badge variant={proveedor.tipo_persona === "juridica" ? "default" : "secondary"}>
                        {proveedor.tipo_persona === "juridica" ? "Jurídica" : "Natural"}
                      </Badge>
                    </TableCell>
                    <TableCell>{proveedor.municipio}, {proveedor.departamento}</TableCell>
                    <TableCell>{proveedor.correo}</TableCell>
                    <TableCell className="text-right">
                      <Button variant="ghost" size="icon" onClick={() => handleEdit(proveedor)}>
                        <Edit className="w-4 h-4" />
                      </Button>
                      <Button variant="ghost" size="icon" onClick={() => handleDelete(proveedor.id)}>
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

export default function App() {
  const [credentials, setCredentials] = useState(null);
  const [activeSection, setActiveSection] = useState("dashboard");
  const [api, setApi] = useState(null);

  useEffect(() => {
    // Check for saved credentials
    const saved = localStorage.getItem("auth_credentials");
    if (saved) {
      const creds = JSON.parse(saved);
      setCredentials(creds);
      setApi(createAuthAxios(creds));
    }
  }, []);

  const handleLogin = (creds) => {
    setCredentials(creds);
    setApi(createAuthAxios(creds));
    localStorage.setItem("auth_credentials", JSON.stringify(creds));
  };

  const handleLogout = () => {
    setCredentials(null);
    setApi(null);
    localStorage.removeItem("auth_credentials");
    toast.success("Sesión cerrada");
  };

  if (!credentials) {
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
      <AuthContext.Provider value={{ credentials, api }}>
        <div className="flex h-screen bg-slate-100">
          <Sidebar
            activeSection={activeSection}
            setActiveSection={setActiveSection}
            onLogout={handleLogout}
          />
          <main className="flex-1 overflow-auto p-6">
            {activeSection === "dashboard" && <Dashboard api={api} />}
            {activeSection === "entidades" && <EntidadesModule api={api} />}
            {activeSection === "proveedores" && <ProveedoresModule api={api} />}
            {activeSection === "procesos" && <ProcesosModule api={api} />}
          </main>
        </div>
      </AuthContext.Provider>
    </>
  );
}

// ==================== PROCESOS MODULE (Placeholder - will be in separate file) ====================
const ProcesosModule = ({ api }) => {
  return (
    <div className="space-y-6" data-testid="procesos-module">
      <div>
        <h1 className="text-3xl font-bold text-slate-800">Procesos de Contratación</h1>
        <p className="text-slate-600">Gestión de procesos y generación de formatos</p>
      </div>
      <Card>
        <CardContent className="p-8 text-center">
          <FileText className="w-16 h-16 text-slate-300 mx-auto mb-4" />
          <p className="text-slate-500">Módulo de Procesos en construcción...</p>
        </CardContent>
      </Card>
    </div>
  );
};
