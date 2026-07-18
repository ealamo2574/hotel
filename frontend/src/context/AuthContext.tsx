// """
// AuthContext.tsx - Contexto de autenticacion del frontend

// Cambios con JWT:
//   - Al hacer login/register, se almacena el token JWT recibido del backend
//     usando setToken() de api.ts, que lo guarda en localStorage
//   - Al iniciar la aplicacion, se verifica si hay un token almacenado
//     llamando a /auth/me para confirmar que sigue siendo valido
//   - logout() elimina el token de localStorage
//   - Todas las peticiones HTTP incluyen automaticamente el token en el header
//     Authorization: Bearer <token> gracias a la funcion request() en api.ts
// """

import { createContext, useContext, useState, useCallback, useEffect, type ReactNode } from 'react';
import { api, setToken, getToken } from '../services/api';

interface AuthUser {
  username: string;
  role: string;
}

interface AuthContextType {
  user: AuthUser | null;
  login: (name: string, password: string) => Promise<void>;
  register: (name: string, password: string) => Promise<void>;
  logout: () => void;
  isLoading: boolean;
}

const AuthContext = createContext<AuthContextType | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<AuthUser | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // -------------------------------------------------------------------------
  // Al montar el componente, verifica si hay un token JWT almacenado
  // y lo valida contra /auth/me. Esto permite mantener la sesion al recargar.
  // -------------------------------------------------------------------------
  useEffect(() => {
    const token = getToken();
    if (!token) {
      setIsLoading(false);
      return;
    }
    // Verificar que el token sea valido consultando el endpoint /me
    api.auth
      .me()
      .then((data) => {
        setUser({ username: data.username, role: data.role });
      })
      .catch(() => {
        // Si el token expiro o es invalido, lo limpiamos
        setToken(null);
      })
      .finally(() => setIsLoading(false));
  }, []);

  // -------------------------------------------------------------------------
  // login: envia credenciales al backend, recibe JWT y lo almacena
  // -------------------------------------------------------------------------
  const login = useCallback(async (name: string, password: string) => {
    setIsLoading(true);
    try {
      const data = await api.auth.login({ name, password });
      // Almacenar el token JWT en localStorage para usarlo en futuras peticiones
      setToken(data.access_token);
      setUser({ username: data.user.username, role: data.user.role });
    } finally {
      setIsLoading(false);
    }
  }, []);

  // -------------------------------------------------------------------------
  // register: crea un nuevo usuario, recibe JWT y lo almacena
  // -------------------------------------------------------------------------
  const register = useCallback(async (name: string, password: string) => {
    setIsLoading(true);
    try {
      const data = await api.auth.register({ name, password });
      // Almacenar el token JWT para que el usuario quede autenticado
      setToken(data.access_token);
      setUser({ username: data.user.username, role: data.user.role });
    } finally {
      setIsLoading(false);
    }
  }, []);

  // -------------------------------------------------------------------------
  // logout: elimina el token y los datos del usuario
  // -------------------------------------------------------------------------
  const logout = useCallback(() => {
    setToken(null);
    setUser(null);
  }, []);

  return (
    <AuthContext.Provider value={{ user, login, register, logout, isLoading }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used within AuthProvider');
  return ctx;
}
