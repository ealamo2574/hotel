// """
// api.ts - Servicio HTTP centralizado para comunicarse con el backend FastAPI

// Cambios con JWT:
//   - Se agrega getToken()/setToken() para manejar el JWT en localStorage
//   - La funcion request() ahora incluye automaticamente el header
//     Authorization: Bearer <token> en todas las peticiones
//   - Se agrega el endpoint /auth/me para verificar sesion al recargar
// """

const BASE_URL = '/api';

// ---------------------------------------------------------------------------
// Gestion del token JWT en localStorage
// ---------------------------------------------------------------------------
const TOKEN_KEY = 'hotel_token';

export function getToken(): string | null {
  return localStorage.getItem(TOKEN_KEY);
}

export function setToken(token: string | null) {
  if (token) {
    localStorage.setItem(TOKEN_KEY, token);
  } else {
    localStorage.removeItem(TOKEN_KEY);
  }
}

// ---------------------------------------------------------------------------
// Request base con manejo automatico de token JWT
// ---------------------------------------------------------------------------
async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(options?.headers as Record<string, string>),
  };

  // Si hay un token almacenado, lo envia en el header Authorization
  const token = getToken();
  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  const res = await fetch(`${BASE_URL}${url}`, {
    ...options,
    headers,
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || `Error ${res.status}`);
  }

  return res.json();
}

// ---------------------------------------------------------------------------
// Interfaces de tipos (reflejan los schemas de Pydantic del backend)
// ---------------------------------------------------------------------------
export interface UserRegister {
  name: string;
  password: string;
}

export interface UserLogin {
  name: string;
  password: string;
}

export interface ClientOut {
  id_cliente: number;
  name: string;
  age: number;
}

export interface ReserveOut {
  id_reserva: number;
  id_cliente: number;
  id_habitacion: number;
  fecha_inicio: string;
  fecha_fin: string;
  status: string;
}

export interface ReservaCreate {
  name: string;
  age: number;
  fecha_inicio: string;
  fecha_fin: string;
  capacidad: number;
  tipo: string;
  room_id?: number | null;
}

export interface RoomOut {
  id_habitacion: number;
  tipo: string;
  numero: number;
  capacidad: number;
}

// ---------------------------------------------------------------------------
// API methods organizados por recurso
// ---------------------------------------------------------------------------
export const api = {
  auth: {
    register: (data: UserRegister) =>
      request<{ message: string; access_token: string; token_type: string; user: { username: string; role: string } }>('/auth/register', {
        method: 'POST',
        body: JSON.stringify(data),
      }),

    login: (data: UserLogin) =>
      request<{ message: string; access_token: string; token_type: string; user: { id: number; username: string; email: string; role: string } }>('/auth/login', {
        method: 'POST',
        body: JSON.stringify(data),
      }),

    // /auth/me: verifica si el token almacenado sigue siendo valido
    me: () =>
      request<{ id: number; username: string; email: string; role: string }>('/auth/me'),
  },

  reservas: {
    list: () => request<ReserveOut[]>('/reservas/list'),
    create: (data: ReservaCreate) =>
      request<ReserveOut>('/reservas/', {
        method: 'POST',
        body: JSON.stringify(data),
      }),
    cancel: (id: number) =>
      request<{ message: string }>(`/reservas/${id}/cancel`, { method: 'PATCH' }),
    checkIn: (id: number) =>
      request<{ message: string }>(`/reservas/${id}/check_in`, { method: 'PATCH' }),
    checkOut: (id: number) =>
      request<{ message: string }>(`/reservas/${id}/check_out`, { method: 'PATCH' }),
  },

  rooms: {
    available: (entrada: string, salida: string, tipo?: string, capacidad?: number) => {
      const params = new URLSearchParams({ entrada, salida });
      if (tipo) params.append('tipo', tipo);
      if (capacidad !== undefined) params.append('capacidad', String(capacidad));
      return request<RoomOut[]>(`/rooms/available?${params}`);
    },
  },

  clients: {
    list: (params?: { name?: string; id_cliente?: number; age?: number }) => {
      const searchParams = new URLSearchParams();
      if (params?.name) searchParams.append('name', params.name);
      if (params?.id_cliente) searchParams.append('id_cliente', String(params.id_cliente));
      if (params?.age !== undefined) searchParams.append('age', String(params.age));
      const qs = searchParams.toString();
      return request<ClientOut[]>(`/clientes/listar${qs ? `?${qs}` : ''}`);
    },
  },
};
