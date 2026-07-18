import { useEffect, useState } from 'react';
import { api, type ReserveOut } from '../services/api';
import { Link } from 'react-router-dom';

const statusStyles: Record<string, string> = {
  pending: 'bg-amber-100 text-amber-800 border-amber-200',
  active: 'bg-green-100 text-green-800 border-green-200',
  finished: 'bg-gray-100 text-gray-600 border-gray-200',
  cancelled: 'bg-red-100 text-red-800 border-red-200',
};

const statusLabels: Record<string, string> = {
  pending: 'Pendiente',
  active: 'Activa',
  finished: 'Finalizada',
  cancelled: 'Cancelada',
};

export default function Reservations() {
  const [reservas, setReservas] = useState<ReserveOut[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [actionMsg, setActionMsg] = useState<{ type: 'success' | 'error'; text: string } | null>(null);

  const load = () => {
    setLoading(true);
    api.reservas
      .list()
      .then(setReservas)
      .catch(() => setError('Error al cargar reservas'))
      .finally(() => setLoading(false));
  };

  useEffect(load, []);

  const doAction = async (id: number, action: 'cancel' | 'checkIn' | 'checkOut', label: string) => {
    try {
      if (action === 'cancel') await api.reservas.cancel(id);
      else if (action === 'checkIn') await api.reservas.checkIn(id);
      else await api.reservas.checkOut(id);
      setActionMsg({ type: 'success', text: `${label} exitosa` });
      load();
    } catch (err: any) {
      setActionMsg({ type: 'error', text: err.message });
    }
    setTimeout(() => setActionMsg(null), 3000);
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600" />
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-800">Todas las Reservas</h1>
          <p className="text-gray-500 text-sm mt-1">{reservas.length} reservas registradas</p>
        </div>
        <Link
          to="/reservas/new"
          className="bg-gradient-to-r from-indigo-600 to-purple-600 text-white px-5 py-2.5 rounded-lg font-medium hover:from-indigo-700 hover:to-purple-700 transition-all duration-200 shadow-md text-sm"
        >
          + Nueva Reserva
        </Link>
      </div>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm">{error}</div>
      )}

      {actionMsg && (
        <div
          className={`px-4 py-3 rounded-lg text-sm border ${
            actionMsg.type === 'success'
              ? 'bg-green-50 border-green-200 text-green-700'
              : 'bg-red-50 border-red-200 text-red-700'
          }`}
        >
          {actionMsg.text}
        </div>
      )}

      {reservas.length === 0 ? (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-12 text-center">
          <span className="text-5xl">📭</span>
          <p className="text-gray-500 mt-3">No hay reservas registradas</p>
          <Link
            to="/reservas/new"
            className="inline-block mt-4 text-indigo-600 hover:text-indigo-800 font-medium"
          >
            Crear primera reserva
          </Link>
        </div>
      ) : (
        <div className="grid gap-4">
          {reservas.map((r) => {
            const canCancel = r.status === 'pending';
            const canCheckIn = r.status === 'pending';
            const canCheckOut = r.status === 'active';
            return (
              <div
                key={r.id_reserva}
                className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 hover:shadow-md transition-all duration-200"
              >
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="flex-1 space-y-1">
                    <div className="flex items-center gap-2">
                      <span className="text-lg font-semibold text-gray-800">
                        Reserva #{r.id_reserva}
                      </span>
                      <span
                        className={`text-xs font-medium px-2.5 py-0.5 rounded-full border ${
                          statusStyles[r.status] || 'bg-gray-100 text-gray-600'
                        }`}
                      >
                        {statusLabels[r.status] || r.status}
                      </span>
                    </div>
                    <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm text-gray-600">
                      <span>Cliente #{r.id_cliente}</span>
                      <span>Habitación #{r.id_habitacion}</span>
                      <span>
                        {new Date(r.fecha_inicio).toLocaleDateString('es-ES')} →{' '}
                        {new Date(r.fecha_fin).toLocaleDateString('es-ES')}
                      </span>
                    </div>
                  </div>
                  <div className="flex gap-2 flex-shrink-0">
                    {canCancel && (
                      <button
                        onClick={() => doAction(r.id_reserva, 'cancel', 'Cancelación')}
                        className="px-3 py-1.5 text-sm font-medium rounded-lg border border-red-300 text-red-700 hover:bg-red-50 transition-all duration-200"
                      >
                        Cancelar
                      </button>
                    )}
                    {canCheckIn && (
                      <button
                        onClick={() => doAction(r.id_reserva, 'checkIn', 'Check-in')}
                        className="px-3 py-1.5 text-sm font-medium rounded-lg bg-green-600 text-white hover:bg-green-700 transition-all duration-200"
                      >
                        Check-in
                      </button>
                    )}
                    {canCheckOut && (
                      <button
                        onClick={() => doAction(r.id_reserva, 'checkOut', 'Check-out')}
                        className="px-3 py-1.5 text-sm font-medium rounded-lg bg-blue-600 text-white hover:bg-blue-700 transition-all duration-200"
                      >
                        Check-out
                      </button>
                    )}
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
