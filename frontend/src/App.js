import { useState, useEffect, createContext, useContext } from "react";
import "@/App.css";
import { BrowserRouter, Routes, Route, Navigate, useNavigate } from "react-router-dom";
import axios from "axios";
import { Toaster, toast } from "sonner";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogFooter } from "@/components/ui/dialog";
import { Badge } from "@/components/ui/badge";
import { Textarea } from "@/components/ui/textarea";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Calendar } from "@/components/ui/calendar";
import { Popover, PopoverContent, PopoverTrigger } from "@/components/ui/popover";
import { format } from "date-fns";
import { es } from "date-fns/locale";
import { 
  FileText, 
  Users, 
  LogOut, 
  Plus, 
  Edit, 
  Trash2, 
  Calendar as CalendarIcon,
  BarChart3,
  Shield,
  User,
  AlertTriangle,
  CheckCircle,
  Clock,
  DollarSign,
  UserPlus
} from "lucide-react";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Auth Context
const AuthContext = createContext(null);

export const useAuth = () => useContext(AuthContext);

const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [token, setToken] = useState(localStorage.getItem("token"));

  useEffect(() => {
    const checkAuth = async () => {
      const savedToken = localStorage.getItem("token");
      if (savedToken) {
        try {
          const response = await axios.get(`${API}/auth/me`, {
            headers: { Authorization: `Bearer ${savedToken}` }
          });
          setUser(response.data);
          setToken(savedToken);
        } catch (error) {
          localStorage.removeItem("token");
          setToken(null);
          setUser(null);
        }
      }
      setLoading(false);
    };
    checkAuth();
  }, []);

  const login = async (email, password) => {
    const response = await axios.post(`${API}/auth/login`, { email, password });
    const { access_token, user: userData } = response.data;
    localStorage.setItem("token", access_token);
    setToken(access_token);
    setUser(userData);
    return userData;
  };

  const setupAdmin = async (data) => {
    const response = await axios.post(`${API}/auth/setup`, data);
    const { access_token, user: userData } = response.data;
    localStorage.setItem("token", access_token);
    setToken(access_token);
    setUser(userData);
    return userData;
  };

  const logout = () => {
    localStorage.removeItem("token");
    setToken(null);
    setUser(null);
  };

  const authAxios = axios.create({
    baseURL: API,
    headers: token ? { Authorization: `Bearer ${token}` } : {}
  });

  return (
    <AuthContext.Provider value={{ user, token, login, setupAdmin, logout, loading, authAxios, isAdmin: user?.role === "admin" }}>
      {children}
    </AuthContext.Provider>
  );
};

// Protected Route Component
const ProtectedRoute = ({ children, adminOnly = false }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-900">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/login" />;
  }

  if (adminOnly && user.role !== "admin") {
    return <Navigate to="/dashboard" />;
  }

  return children;
};

// Login Page
const LoginPage = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [needsSetup, setNeedsSetup] = useState(false);
  const [checkingSetup, setCheckingSetup] = useState(true);
  const { login, setupAdmin, user } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    if (user) navigate("/dashboard");
  }, [user, navigate]);

  useEffect(() => {
    const checkSetup = async () => {
      try {
        const response = await axios.get(`${API}/auth/needs-setup`);
        setNeedsSetup(response.data.needs_setup);
      } catch (error) {
        console.error("Error checking setup:", error);
      } finally {
        setCheckingSetup(false);
      }
    };
    checkSetup();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    try {
      await login(email, password);
      toast.success("¡Bienvenido!");
      navigate("/dashboard");
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al iniciar sesión");
    } finally {
      setIsLoading(false);
    }
  };

  if (checkingSetup) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (needsSetup) {
    return <SetupPage onComplete={() => setNeedsSetup(false)} />;
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 p-4">
      <Card className="w-full max-w-md bg-slate-800 border-slate-700">
        <CardHeader className="text-center">
          <div className="mx-auto mb-4 h-12 w-12 bg-blue-600 rounded-lg flex items-center justify-center">
            <FileText className="h-6 w-6 text-white" />
          </div>
          <CardTitle className="text-2xl text-white">Gestión de Contratos</CardTitle>
          <CardDescription className="text-slate-400">Inicia sesión para continuar</CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="email" className="text-slate-200">Email</Label>
              <Input
                id="email"
                type="email"
                placeholder="tu@email.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="bg-slate-700 border-slate-600 text-white placeholder:text-slate-400"
                required
                data-testid="login-email"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="password" className="text-slate-200">Contraseña</Label>
              <Input
                id="password"
                type="password"
                placeholder="••••••••"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="bg-slate-700 border-slate-600 text-white placeholder:text-slate-400"
                required
                data-testid="login-password"
              />
            </div>
            <Button type="submit" className="w-full bg-blue-600 hover:bg-blue-700" disabled={isLoading} data-testid="login-submit">
              {isLoading ? "Cargando..." : "Iniciar Sesión"}
            </Button>
          </form>
          <div className="mt-4 text-center text-slate-500 text-sm">
            Contacte al administrador para obtener acceso
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

// Setup Page (First Admin Creation)
const SetupPage = ({ onComplete }) => {
  const [formData, setFormData] = useState({
    email: "",
    password: "",
    nombre: "",
    apellido: ""
  });
  const [isLoading, setIsLoading] = useState(false);
  const { setupAdmin } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    try {
      await setupAdmin(formData);
      toast.success("¡Sistema configurado! Bienvenido Administrador");
      onComplete();
      navigate("/dashboard");
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al configurar");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 p-4">
      <Card className="w-full max-w-md bg-slate-800 border-slate-700">
        <CardHeader className="text-center">
          <div className="mx-auto mb-4 h-12 w-12 bg-amber-600 rounded-lg flex items-center justify-center">
            <Shield className="h-6 w-6 text-white" />
          </div>
          <CardTitle className="text-2xl text-white">Configuración Inicial</CardTitle>
          <CardDescription className="text-slate-400">Crea la cuenta de administrador del sistema</CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="nombre" className="text-slate-200">Nombre</Label>
                <Input
                  id="nombre"
                  placeholder="Juan"
                  value={formData.nombre}
                  onChange={(e) => setFormData({ ...formData, nombre: e.target.value })}
                  className="bg-slate-700 border-slate-600 text-white placeholder:text-slate-400"
                  required
                  data-testid="setup-nombre"
                />
              </div>
              <div className="space-y-2">
                <Label htmlFor="apellido" className="text-slate-200">Apellido</Label>
                <Input
                  id="apellido"
                  placeholder="Pérez"
                  value={formData.apellido}
                  onChange={(e) => setFormData({ ...formData, apellido: e.target.value })}
                  className="bg-slate-700 border-slate-600 text-white placeholder:text-slate-400"
                  required
                  data-testid="setup-apellido"
                />
              </div>
            </div>
            <div className="space-y-2">
              <Label htmlFor="email" className="text-slate-200">Email</Label>
              <Input
                id="email"
                type="email"
                placeholder="admin@empresa.com"
                value={formData.email}
                onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                className="bg-slate-700 border-slate-600 text-white placeholder:text-slate-400"
                required
                data-testid="setup-email"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="password" className="text-slate-200">Contraseña</Label>
              <Input
                id="password"
                type="password"
                placeholder="••••••••"
                value={formData.password}
                onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                className="bg-slate-700 border-slate-600 text-white placeholder:text-slate-400"
                required
                minLength={6}
                data-testid="setup-password"
              />
            </div>
            <Button type="submit" className="w-full bg-amber-600 hover:bg-amber-700" disabled={isLoading} data-testid="setup-submit">
              {isLoading ? "Configurando..." : "Crear Administrador"}
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  );
};

// Sidebar Component
const Sidebar = () => {
  const { user, logout, isAdmin } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
    toast.success("Sesión cerrada");
  };

  return (
    <div className="w-64 bg-slate-800 min-h-screen p-4 flex flex-col border-r border-slate-700">
      <div className="mb-8">
        <div className="flex items-center gap-3 mb-6">
          <div className="h-10 w-10 bg-blue-600 rounded-lg flex items-center justify-center">
            <FileText className="h-5 w-5 text-white" />
          </div>
          <span className="text-white font-semibold text-lg">Contratos</span>
        </div>
        <div className="bg-slate-700/50 rounded-lg p-3">
          <p className="text-white font-medium truncate">{user?.nombre} {user?.apellido}</p>
          <p className="text-slate-400 text-sm truncate">{user?.email}</p>
          <Badge className={`mt-2 ${user?.role === 'admin' ? 'bg-amber-600' : 'bg-blue-600'}`}>
            {user?.role === 'admin' ? <><Shield className="h-3 w-3 mr-1" />Admin</> : <><User className="h-3 w-3 mr-1" />Usuario</>}
          </Badge>
        </div>
      </div>

      <nav className="flex-1 space-y-2">
        <button
          onClick={() => navigate("/dashboard")}
          className="w-full flex items-center gap-3 px-3 py-2 text-slate-200 hover:bg-slate-700 rounded-lg transition-colors"
          data-testid="nav-dashboard"
        >
          <BarChart3 className="h-5 w-5" />
          Dashboard
        </button>
        <button
          onClick={() => navigate("/contratos")}
          className="w-full flex items-center gap-3 px-3 py-2 text-slate-200 hover:bg-slate-700 rounded-lg transition-colors"
          data-testid="nav-contratos"
        >
          <FileText className="h-5 w-5" />
          Contratos
        </button>
        {isAdmin && (
          <button
            onClick={() => navigate("/usuarios")}
            className="w-full flex items-center gap-3 px-3 py-2 text-slate-200 hover:bg-slate-700 rounded-lg transition-colors"
            data-testid="nav-usuarios"
          >
            <Users className="h-5 w-5" />
            Usuarios
          </button>
        )}
      </nav>

      <button
        onClick={handleLogout}
        className="flex items-center gap-3 px-3 py-2 text-red-400 hover:bg-red-900/20 rounded-lg transition-colors mt-auto"
        data-testid="logout-btn"
      >
        <LogOut className="h-5 w-5" />
        Cerrar Sesión
      </button>
    </div>
  );
};

// Layout Component
const Layout = ({ children }) => {
  return (
    <div className="flex min-h-screen bg-slate-900">
      <Sidebar />
      <main className="flex-1 p-6 overflow-auto">
        {children}
      </main>
    </div>
  );
};

// Dashboard Page
const DashboardPage = () => {
  const { authAxios } = useAuth();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await authAxios.get("/dashboard/stats");
        setStats(response.data);
      } catch (error) {
        toast.error("Error al cargar estadísticas");
      } finally {
        setLoading(false);
      }
    };
    fetchStats();
  }, [authAxios]);

  if (loading) {
    return (
      <Layout>
        <div className="flex items-center justify-center h-full">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
        </div>
      </Layout>
    );
  }

  const statCards = [
    { title: "Total Contratos", value: stats?.total || 0, icon: FileText, color: "bg-blue-600" },
    { title: "Activos", value: stats?.activos || 0, icon: CheckCircle, color: "bg-green-600" },
    { title: "Por Vencer (30 días)", value: stats?.por_vencer || 0, icon: AlertTriangle, color: "bg-amber-600" },
    { title: "Vencidos", value: stats?.vencidos || 0, icon: Clock, color: "bg-red-600" },
  ];

  return (
    <Layout>
      <div className="space-y-6">
        <div>
          <h1 className="text-3xl font-bold text-white">Dashboard</h1>
          <p className="text-slate-400 mt-1">Resumen de tu gestión de contratos</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {statCards.map((stat, idx) => (
            <Card key={idx} className="bg-slate-800 border-slate-700">
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-slate-400 text-sm">{stat.title}</p>
                    <p className="text-3xl font-bold text-white mt-1">{stat.value}</p>
                  </div>
                  <div className={`${stat.color} p-3 rounded-lg`}>
                    <stat.icon className="h-6 w-6 text-white" />
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <Card className="bg-slate-800 border-slate-700">
            <CardHeader>
              <CardTitle className="text-white">Monto Total</CardTitle>
              <CardDescription className="text-slate-400">Valor acumulado de contratos</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="flex items-center gap-4">
                <div className="bg-green-600 p-4 rounded-lg">
                  <DollarSign className="h-8 w-8 text-white" />
                </div>
                <div>
                  <p className="text-4xl font-bold text-white">
                    ${stats?.monto_total?.toLocaleString() || 0}
                  </p>
                  <p className="text-slate-400">Total en contratos</p>
                </div>
              </div>
            </CardContent>
          </Card>

          <Card className="bg-slate-800 border-slate-700">
            <CardHeader>
              <CardTitle className="text-white">Por Tipo</CardTitle>
              <CardDescription className="text-slate-400">Distribución de contratos</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-3">
                {Object.entries(stats?.por_tipo || {}).map(([tipo, count]) => (
                  <div key={tipo} className="flex items-center justify-between">
                    <span className="text-slate-300 capitalize">{tipo}</span>
                    <Badge className="bg-blue-600">{count}</Badge>
                  </div>
                ))}
                {Object.keys(stats?.por_tipo || {}).length === 0 && (
                  <p className="text-slate-400 text-center py-4">No hay contratos aún</p>
                )}
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </Layout>
  );
};

// Contract Form Dialog
const ContratoFormDialog = ({ contrato, onSave, onClose, open }) => {
  const [formData, setFormData] = useState({
    titulo: "",
    descripcion: "",
    tipo: "comercial",
    fecha_inicio: new Date(),
    fecha_fin: new Date(),
    monto: "",
    partes: "",
    estado: "activo"
  });
  const [isLoading, setIsLoading] = useState(false);
  const { authAxios } = useAuth();

  useEffect(() => {
    if (contrato) {
      setFormData({
        titulo: contrato.titulo,
        descripcion: contrato.descripcion,
        tipo: contrato.tipo,
        fecha_inicio: new Date(contrato.fecha_inicio),
        fecha_fin: new Date(contrato.fecha_fin),
        monto: contrato.monto?.toString() || "",
        partes: contrato.partes?.join(", ") || "",
        estado: contrato.estado
      });
    } else {
      setFormData({
        titulo: "",
        descripcion: "",
        tipo: "comercial",
        fecha_inicio: new Date(),
        fecha_fin: new Date(),
        monto: "",
        partes: "",
        estado: "activo"
      });
    }
  }, [contrato, open]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    try {
      const payload = {
        ...formData,
        monto: formData.monto ? parseFloat(formData.monto) : null,
        partes: formData.partes ? formData.partes.split(",").map(p => p.trim()).filter(p => p) : [],
        fecha_inicio: formData.fecha_inicio.toISOString(),
        fecha_fin: formData.fecha_fin.toISOString()
      };

      if (contrato) {
        await authAxios.put(`/contratos/${contrato.id}`, payload);
        toast.success("Contrato actualizado");
      } else {
        await authAxios.post("/contratos", payload);
        toast.success("Contrato creado");
      }
      onSave();
      onClose();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al guardar contrato");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Dialog open={open} onOpenChange={onClose}>
      <DialogContent className="bg-slate-800 border-slate-700 text-white max-w-2xl max-h-[90vh] overflow-y-auto">
        <DialogHeader>
          <DialogTitle>{contrato ? "Editar Contrato" : "Nuevo Contrato"}</DialogTitle>
          <DialogDescription className="text-slate-400">
            {contrato ? "Modifica los datos del contrato" : "Completa los datos para crear un nuevo contrato"}
          </DialogDescription>
        </DialogHeader>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="space-y-2">
            <Label className="text-slate-200">Título</Label>
            <Input
              value={formData.titulo}
              onChange={(e) => setFormData({ ...formData, titulo: e.target.value })}
              className="bg-slate-700 border-slate-600 text-white"
              required
              data-testid="contrato-titulo"
            />
          </div>

          <div className="space-y-2">
            <Label className="text-slate-200">Descripción</Label>
            <Textarea
              value={formData.descripcion}
              onChange={(e) => setFormData({ ...formData, descripcion: e.target.value })}
              className="bg-slate-700 border-slate-600 text-white min-h-[100px]"
              required
              data-testid="contrato-descripcion"
            />
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="space-y-2">
              <Label className="text-slate-200">Tipo</Label>
              <Select value={formData.tipo} onValueChange={(v) => setFormData({ ...formData, tipo: v })}>
                <SelectTrigger className="bg-slate-700 border-slate-600 text-white" data-testid="contrato-tipo">
                  <SelectValue />
                </SelectTrigger>
                <SelectContent className="bg-slate-700 border-slate-600">
                  <SelectItem value="laboral" className="text-white">Laboral</SelectItem>
                  <SelectItem value="comercial" className="text-white">Comercial</SelectItem>
                  <SelectItem value="alquiler" className="text-white">Alquiler</SelectItem>
                  <SelectItem value="otro" className="text-white">Otro</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <Label className="text-slate-200">Estado</Label>
              <Select value={formData.estado} onValueChange={(v) => setFormData({ ...formData, estado: v })}>
                <SelectTrigger className="bg-slate-700 border-slate-600 text-white" data-testid="contrato-estado">
                  <SelectValue />
                </SelectTrigger>
                <SelectContent className="bg-slate-700 border-slate-600">
                  <SelectItem value="activo" className="text-white">Activo</SelectItem>
                  <SelectItem value="pendiente" className="text-white">Pendiente</SelectItem>
                  <SelectItem value="vencido" className="text-white">Vencido</SelectItem>
                  <SelectItem value="cancelado" className="text-white">Cancelado</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="space-y-2">
              <Label className="text-slate-200">Fecha Inicio</Label>
              <Popover>
                <PopoverTrigger asChild>
                  <Button variant="outline" className="w-full justify-start text-left bg-slate-700 border-slate-600 text-white hover:bg-slate-600" data-testid="contrato-fecha-inicio">
                    <CalendarIcon className="mr-2 h-4 w-4" />
                    {format(formData.fecha_inicio, "PPP", { locale: es })}
                  </Button>
                </PopoverTrigger>
                <PopoverContent className="w-auto p-0 bg-slate-700 border-slate-600">
                  <Calendar
                    mode="single"
                    selected={formData.fecha_inicio}
                    onSelect={(date) => date && setFormData({ ...formData, fecha_inicio: date })}
                    className="bg-slate-700 text-white"
                  />
                </PopoverContent>
              </Popover>
            </div>

            <div className="space-y-2">
              <Label className="text-slate-200">Fecha Fin</Label>
              <Popover>
                <PopoverTrigger asChild>
                  <Button variant="outline" className="w-full justify-start text-left bg-slate-700 border-slate-600 text-white hover:bg-slate-600" data-testid="contrato-fecha-fin">
                    <CalendarIcon className="mr-2 h-4 w-4" />
                    {format(formData.fecha_fin, "PPP", { locale: es })}
                  </Button>
                </PopoverTrigger>
                <PopoverContent className="w-auto p-0 bg-slate-700 border-slate-600">
                  <Calendar
                    mode="single"
                    selected={formData.fecha_fin}
                    onSelect={(date) => date && setFormData({ ...formData, fecha_fin: date })}
                    className="bg-slate-700 text-white"
                  />
                </PopoverContent>
              </Popover>
            </div>
          </div>

          <div className="space-y-2">
            <Label className="text-slate-200">Monto (opcional)</Label>
            <Input
              type="number"
              value={formData.monto}
              onChange={(e) => setFormData({ ...formData, monto: e.target.value })}
              className="bg-slate-700 border-slate-600 text-white"
              placeholder="0.00"
              data-testid="contrato-monto"
            />
          </div>

          <div className="space-y-2">
            <Label className="text-slate-200">Partes involucradas (separadas por coma)</Label>
            <Input
              value={formData.partes}
              onChange={(e) => setFormData({ ...formData, partes: e.target.value })}
              className="bg-slate-700 border-slate-600 text-white"
              placeholder="Empresa A, Empresa B"
              data-testid="contrato-partes"
            />
          </div>

          <DialogFooter>
            <Button type="button" variant="outline" onClick={onClose} className="border-slate-600 text-slate-300 hover:bg-slate-700">
              Cancelar
            </Button>
            <Button type="submit" className="bg-blue-600 hover:bg-blue-700" disabled={isLoading} data-testid="contrato-submit">
              {isLoading ? "Guardando..." : contrato ? "Actualizar" : "Crear"}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  );
};

// Contracts Page
const ContratosPage = () => {
  const { authAxios, isAdmin } = useAuth();
  const [contratos, setContratos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [selectedContrato, setSelectedContrato] = useState(null);
  const [filterTipo, setFilterTipo] = useState("all");
  const [filterEstado, setFilterEstado] = useState("all");

  const fetchContratos = async () => {
    setLoading(true);
    try {
      const params = new URLSearchParams();
      if (filterTipo !== "all") params.append("tipo", filterTipo);
      if (filterEstado !== "all") params.append("estado", filterEstado);
      
      const response = await authAxios.get(`/contratos?${params}`);
      setContratos(response.data);
    } catch (error) {
      toast.error("Error al cargar contratos");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchContratos();
  }, [filterTipo, filterEstado]);

  const handleDelete = async (id) => {
    if (!window.confirm("¿Estás seguro de eliminar este contrato?")) return;
    try {
      await authAxios.delete(`/contratos/${id}`);
      toast.success("Contrato eliminado");
      fetchContratos();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al eliminar");
    }
  };

  const handleEdit = (contrato) => {
    setSelectedContrato(contrato);
    setDialogOpen(true);
  };

  const handleNew = () => {
    setSelectedContrato(null);
    setDialogOpen(true);
  };

  const getEstadoBadge = (estado) => {
    const colors = {
      activo: "bg-green-600",
      pendiente: "bg-amber-600",
      vencido: "bg-red-600",
      cancelado: "bg-slate-600"
    };
    return <Badge className={colors[estado] || "bg-slate-600"}>{estado}</Badge>;
  };

  return (
    <Layout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Contratos</h1>
            <p className="text-slate-400 mt-1">
              {isAdmin ? "Gestiona todos los contratos" : "Gestiona tus contratos"}
            </p>
          </div>
          <Button onClick={handleNew} className="bg-blue-600 hover:bg-blue-700" data-testid="new-contrato-btn">
            <Plus className="h-4 w-4 mr-2" />
            Nuevo Contrato
          </Button>
        </div>

        <div className="flex gap-4">
          <Select value={filterTipo} onValueChange={setFilterTipo}>
            <SelectTrigger className="w-48 bg-slate-800 border-slate-700 text-white" data-testid="filter-tipo">
              <SelectValue placeholder="Filtrar por tipo" />
            </SelectTrigger>
            <SelectContent className="bg-slate-700 border-slate-600">
              <SelectItem value="all" className="text-white">Todos los tipos</SelectItem>
              <SelectItem value="laboral" className="text-white">Laboral</SelectItem>
              <SelectItem value="comercial" className="text-white">Comercial</SelectItem>
              <SelectItem value="alquiler" className="text-white">Alquiler</SelectItem>
              <SelectItem value="otro" className="text-white">Otro</SelectItem>
            </SelectContent>
          </Select>

          <Select value={filterEstado} onValueChange={setFilterEstado}>
            <SelectTrigger className="w-48 bg-slate-800 border-slate-700 text-white" data-testid="filter-estado">
              <SelectValue placeholder="Filtrar por estado" />
            </SelectTrigger>
            <SelectContent className="bg-slate-700 border-slate-600">
              <SelectItem value="all" className="text-white">Todos los estados</SelectItem>
              <SelectItem value="activo" className="text-white">Activo</SelectItem>
              <SelectItem value="pendiente" className="text-white">Pendiente</SelectItem>
              <SelectItem value="vencido" className="text-white">Vencido</SelectItem>
              <SelectItem value="cancelado" className="text-white">Cancelado</SelectItem>
            </SelectContent>
          </Select>
        </div>

        <Card className="bg-slate-800 border-slate-700">
          <CardContent className="p-0">
            {loading ? (
              <div className="flex items-center justify-center py-12">
                <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500"></div>
              </div>
            ) : contratos.length === 0 ? (
              <div className="text-center py-12">
                <FileText className="h-12 w-12 text-slate-500 mx-auto mb-4" />
                <p className="text-slate-400">No hay contratos</p>
                <Button onClick={handleNew} className="mt-4 bg-blue-600 hover:bg-blue-700">
                  Crear primer contrato
                </Button>
              </div>
            ) : (
              <Table>
                <TableHeader>
                  <TableRow className="border-slate-700 hover:bg-slate-700/50">
                    <TableHead className="text-slate-300">Título</TableHead>
                    <TableHead className="text-slate-300">Tipo</TableHead>
                    <TableHead className="text-slate-300">Estado</TableHead>
                    <TableHead className="text-slate-300">Fecha Inicio</TableHead>
                    <TableHead className="text-slate-300">Fecha Fin</TableHead>
                    <TableHead className="text-slate-300">Monto</TableHead>
                    <TableHead className="text-slate-300 text-right">Acciones</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {contratos.map((contrato) => (
                    <TableRow key={contrato.id} className="border-slate-700 hover:bg-slate-700/50">
                      <TableCell className="text-white font-medium">{contrato.titulo}</TableCell>
                      <TableCell className="text-slate-300 capitalize">{contrato.tipo}</TableCell>
                      <TableCell>{getEstadoBadge(contrato.estado)}</TableCell>
                      <TableCell className="text-slate-300">
                        {format(new Date(contrato.fecha_inicio), "dd/MM/yyyy")}
                      </TableCell>
                      <TableCell className="text-slate-300">
                        {format(new Date(contrato.fecha_fin), "dd/MM/yyyy")}
                      </TableCell>
                      <TableCell className="text-slate-300">
                        {contrato.monto ? `$${contrato.monto.toLocaleString()}` : "-"}
                      </TableCell>
                      <TableCell className="text-right">
                        <Button
                          variant="ghost"
                          size="sm"
                          onClick={() => handleEdit(contrato)}
                          className="text-blue-400 hover:text-blue-300 hover:bg-blue-900/20"
                          data-testid={`edit-contrato-${contrato.id}`}
                        >
                          <Edit className="h-4 w-4" />
                        </Button>
                        <Button
                          variant="ghost"
                          size="sm"
                          onClick={() => handleDelete(contrato.id)}
                          className="text-red-400 hover:text-red-300 hover:bg-red-900/20"
                          data-testid={`delete-contrato-${contrato.id}`}
                        >
                          <Trash2 className="h-4 w-4" />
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

      <ContratoFormDialog
        contrato={selectedContrato}
        open={dialogOpen}
        onClose={() => setDialogOpen(false)}
        onSave={fetchContratos}
      />
    </Layout>
  );
};

// User Form Dialog (Admin creates users)
const UserFormDialog = ({ onSave, onClose, open }) => {
  const [formData, setFormData] = useState({
    email: "",
    password: "",
    nombre: "",
    apellido: "",
    role: "user"
  });
  const [isLoading, setIsLoading] = useState(false);
  const { authAxios } = useAuth();

  useEffect(() => {
    if (open) {
      setFormData({
        email: "",
        password: "",
        nombre: "",
        apellido: "",
        role: "user"
      });
    }
  }, [open]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    try {
      await authAxios.post("/users", formData);
      toast.success("Usuario creado exitosamente");
      onSave();
      onClose();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al crear usuario");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Dialog open={open} onOpenChange={onClose}>
      <DialogContent className="bg-slate-800 border-slate-700 text-white max-w-md">
        <DialogHeader>
          <DialogTitle className="flex items-center gap-2">
            <UserPlus className="h-5 w-5" />
            Nuevo Usuario
          </DialogTitle>
          <DialogDescription className="text-slate-400">
            Crea una nueva cuenta de usuario en el sistema
          </DialogDescription>
        </DialogHeader>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div className="space-y-2">
              <Label className="text-slate-200">Nombre</Label>
              <Input
                value={formData.nombre}
                onChange={(e) => setFormData({ ...formData, nombre: e.target.value })}
                className="bg-slate-700 border-slate-600 text-white"
                placeholder="Juan"
                required
                data-testid="new-user-nombre"
              />
            </div>
            <div className="space-y-2">
              <Label className="text-slate-200">Apellido</Label>
              <Input
                value={formData.apellido}
                onChange={(e) => setFormData({ ...formData, apellido: e.target.value })}
                className="bg-slate-700 border-slate-600 text-white"
                placeholder="Pérez"
                required
                data-testid="new-user-apellido"
              />
            </div>
          </div>

          <div className="space-y-2">
            <Label className="text-slate-200">Email</Label>
            <Input
              type="email"
              value={formData.email}
              onChange={(e) => setFormData({ ...formData, email: e.target.value })}
              className="bg-slate-700 border-slate-600 text-white"
              placeholder="usuario@empresa.com"
              required
              data-testid="new-user-email"
            />
          </div>

          <div className="space-y-2">
            <Label className="text-slate-200">Contraseña</Label>
            <Input
              type="password"
              value={formData.password}
              onChange={(e) => setFormData({ ...formData, password: e.target.value })}
              className="bg-slate-700 border-slate-600 text-white"
              placeholder="••••••••"
              required
              minLength={6}
              data-testid="new-user-password"
            />
          </div>

          <div className="space-y-2">
            <Label className="text-slate-200">Rol</Label>
            <Select value={formData.role} onValueChange={(v) => setFormData({ ...formData, role: v })}>
              <SelectTrigger className="bg-slate-700 border-slate-600 text-white" data-testid="new-user-role">
                <SelectValue />
              </SelectTrigger>
              <SelectContent className="bg-slate-700 border-slate-600">
                <SelectItem value="user" className="text-white">
                  <div className="flex items-center gap-2">
                    <User className="h-4 w-4" />
                    Usuario
                  </div>
                </SelectItem>
                <SelectItem value="admin" className="text-white">
                  <div className="flex items-center gap-2">
                    <Shield className="h-4 w-4" />
                    Administrador
                  </div>
                </SelectItem>
              </SelectContent>
            </Select>
          </div>

          <DialogFooter>
            <Button type="button" variant="outline" onClick={onClose} className="border-slate-600 text-slate-300 hover:bg-slate-700">
              Cancelar
            </Button>
            <Button type="submit" className="bg-blue-600 hover:bg-blue-700" disabled={isLoading} data-testid="new-user-submit">
              {isLoading ? "Creando..." : "Crear Usuario"}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  );
};

// Users Management Page (Admin Only)
const UsuariosPage = () => {
  const { authAxios, user: currentUser } = useAuth();
  const [usuarios, setUsuarios] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);

  const fetchUsuarios = async () => {
    setLoading(true);
    try {
      const response = await authAxios.get("/users");
      setUsuarios(response.data);
    } catch (error) {
      toast.error("Error al cargar usuarios");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchUsuarios();
  }, []);

  const handleToggleRole = async (userId, currentRole) => {
    const newRole = currentRole === "admin" ? "user" : "admin";
    try {
      await authAxios.put(`/users/${userId}/role?role=${newRole}`);
      toast.success(`Rol actualizado a ${newRole === 'admin' ? 'Administrador' : 'Usuario'}`);
      fetchUsuarios();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al cambiar rol");
    }
  };

  const handleToggleActive = async (userId) => {
    try {
      await authAxios.put(`/users/${userId}/toggle-active`);
      toast.success("Estado actualizado");
      fetchUsuarios();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al cambiar estado");
    }
  };

  const handleDelete = async (userId) => {
    if (!window.confirm("¿Estás seguro de eliminar este usuario?")) return;
    try {
      await authAxios.delete(`/users/${userId}`);
      toast.success("Usuario eliminado");
      fetchUsuarios();
    } catch (error) {
      toast.error(error.response?.data?.detail || "Error al eliminar");
    }
  };

  return (
    <Layout>
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-white">Gestión de Usuarios</h1>
            <p className="text-slate-400 mt-1">Administra los usuarios del sistema</p>
          </div>
          <Button onClick={() => setDialogOpen(true)} className="bg-blue-600 hover:bg-blue-700" data-testid="new-user-btn">
            <UserPlus className="h-4 w-4 mr-2" />
            Nuevo Usuario
          </Button>
        </div>

        <Card className="bg-slate-800 border-slate-700">
          <CardContent className="p-0">
            {loading ? (
              <div className="flex items-center justify-center py-12">
                <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500"></div>
              </div>
            ) : (
              <Table>
                <TableHeader>
                  <TableRow className="border-slate-700 hover:bg-slate-700/50">
                    <TableHead className="text-slate-300">Nombre</TableHead>
                    <TableHead className="text-slate-300">Email</TableHead>
                    <TableHead className="text-slate-300">Rol</TableHead>
                    <TableHead className="text-slate-300">Estado</TableHead>
                    <TableHead className="text-slate-300">Fecha Registro</TableHead>
                    <TableHead className="text-slate-300 text-right">Acciones</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {usuarios.map((usuario) => (
                    <TableRow key={usuario.id} className="border-slate-700 hover:bg-slate-700/50">
                      <TableCell className="text-white font-medium">
                        {usuario.nombre} {usuario.apellido}
                        {usuario.id === currentUser?.id && (
                          <Badge className="ml-2 bg-blue-600">Tú</Badge>
                        )}
                      </TableCell>
                      <TableCell className="text-slate-300">{usuario.email}</TableCell>
                      <TableCell>
                        <Badge className={usuario.role === "admin" ? "bg-amber-600" : "bg-blue-600"}>
                          {usuario.role === "admin" ? <><Shield className="h-3 w-3 mr-1" />Admin</> : <><User className="h-3 w-3 mr-1" />Usuario</>}
                        </Badge>
                      </TableCell>
                      <TableCell>
                        <Badge className={usuario.is_active ? "bg-green-600" : "bg-red-600"}>
                          {usuario.is_active ? "Activo" : "Inactivo"}
                        </Badge>
                      </TableCell>
                      <TableCell className="text-slate-300">
                        {format(new Date(usuario.created_at), "dd/MM/yyyy")}
                      </TableCell>
                      <TableCell className="text-right">
                        {usuario.id !== currentUser?.id && (
                          <>
                            <Button
                              variant="ghost"
                              size="sm"
                              onClick={() => handleToggleRole(usuario.id, usuario.role)}
                              className="text-amber-400 hover:text-amber-300 hover:bg-amber-900/20"
                              title={usuario.role === "admin" ? "Cambiar a Usuario" : "Cambiar a Admin"}
                              data-testid={`toggle-role-${usuario.id}`}
                            >
                              <Shield className="h-4 w-4" />
                            </Button>
                            <Button
                              variant="ghost"
                              size="sm"
                              onClick={() => handleToggleActive(usuario.id)}
                              className="text-blue-400 hover:text-blue-300 hover:bg-blue-900/20"
                              title={usuario.is_active ? "Desactivar" : "Activar"}
                              data-testid={`toggle-active-${usuario.id}`}
                            >
                              {usuario.is_active ? <CheckCircle className="h-4 w-4" /> : <Clock className="h-4 w-4" />}
                            </Button>
                            <Button
                              variant="ghost"
                              size="sm"
                              onClick={() => handleDelete(usuario.id)}
                              className="text-red-400 hover:text-red-300 hover:bg-red-900/20"
                              data-testid={`delete-user-${usuario.id}`}
                            >
                              <Trash2 className="h-4 w-4" />
                            </Button>
                          </>
                        )}
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            )}
          </CardContent>
        </Card>
      </div>

      <UserFormDialog
        open={dialogOpen}
        onClose={() => setDialogOpen(false)}
        onSave={fetchUsuarios}
      />
    </Layout>
  );
};

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Toaster richColors position="top-right" />
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <DashboardPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/contratos"
            element={
              <ProtectedRoute>
                <ContratosPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/usuarios"
            element={
              <ProtectedRoute adminOnly>
                <UsuariosPage />
              </ProtectedRoute>
            }
          />
          <Route path="/" element={<Navigate to="/dashboard" replace />} />
          <Route path="*" element={<Navigate to="/dashboard" replace />} />
        </Routes>
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
