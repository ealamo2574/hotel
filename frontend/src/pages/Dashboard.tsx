import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { api, type ReserveOut, type RoomOut } from '../services/api';

const quickLinks = [
  { to: '/reservas/new', label: 'Nueva Reserva', icon: '➕', desc: 'Crear una nueva reserva de habitación', color: 'from-indigo-500 to-purple-600' },
  { to: '/rooms', label: 'Ver Habitaciones', icon: '🛏️', desc: 'Consultar disponibilidad de habitaciones', color: 'from-teal-500 to-emerald-600' },
  { to: '/reservas', label: 'Mis Reservas', icon: '📋', desc: 'Gestionar reservas activas', color: 'from-orange-500 to-red-600' },
  { to: '/clientes', label: 'Clientes', icon: '👤', desc: 'Listado de clientes registrados', color: 'from-blue-500 to-cyan-600' },
];

export default function Dashboard() {
  const [reservas, setReservas] = useState<ReserveOut[]>([]);
  const [rooms, setRooms] = useState<RoomOut[]>([]);
  const [loading, setLoading] = useState(true);

  const today = new Date().toISOString().split('T')[0];
  const tomorrow = new Date(Date.now() + 86400000).toISOString().split('T')[0];

  useEffect(() => {
    Promise.all([
      api.reservas.list(),
      api.rooms.available(today, tomorrow),
    ])
      .then(([r, roomsData]) => {
        setReservas(r);
        setRooms(roomsData);
      })
      .catch(() => {})
      .finally(() => setLoading(false));
  }, []);

  const activeCount = reservas.filter((r) => r.status === 'active').length;
  const pendingCount = reservas.filter((r) => r.status === 'pending').length;

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600" />
      </div>
    );
  }

  return (
    <div className="space-y-8">
      {/* Hero */}
      <div className="bg-gradient-to-r from-indigo-600 to-purple-700 rounded-2xl p-8 text-white shadow-xl">
        <h1 className="text-3xl font-bold">Bienvenido a Hotel Paradise 🏨</h1>
        <p className="text-white/80 mt-2 text-lg">Sistema de gestión de reservas y habitaciones</p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 hover:shadow-md transition-all duration-200">
          <div className="flex items-center gap-3">
            <div className="p-3 bg-indigo-100 rounded-lg">
              <span className="text-2xl">🛏️</span>
            </div>
            <div>
              <p className="text-2xl font-bold text-gray-800">{rooms.length}</p>
              <p className="text-sm text-gray-500">Habitaciones disponibles hoy</p>
            </div>
          </div>
        </div>
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 hover:shadow-md transition-all duration-200">
          <div className="flex items-center gap-3">
            <div className="p-3 bg-green-100 rounded-lg">
              <span className="text-2xl">✅</span>
            </div>
            <div>
              <p className="text-2xl font-bold text-gray-800">{activeCount}</p>
              <p className="text-sm text-gray-500">Reservas activas</p>
            </div>
          </div>
        </div>
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 hover:shadow-md transition-all duration-200">
          <div className="flex items-center gap-3">
            <div className="p-3 bg-amber-100 rounded-lg">
              <span className="text-2xl">⏳</span>
            </div>
            <div>
              <p className="text-2xl font-bold text-gray-800">{pendingCount}</p>
              <p className="text-sm text-gray-500">Reservas pendientes</p>
            </div>
          </div>
        </div>
      </div>

      {/* Quick links */}
      <div>
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Acceso Rápido</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {quickLinks.map((link) => (
            <Link
              key={link.to}
              to={link.to}
              className={`bg-gradient-to-br ${link.color} rounded-xl p-5 text-white shadow-md hover:shadow-lg hover:scale-[1.02] transition-all duration-200`}
            >
              <span className="text-3xl">{link.icon}</span>
              <h3 className="text-lg font-bold mt-2">{link.label}</h3>
              <p className="text-white/80 text-sm mt-1">{link.desc}</p>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}
