import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { api, type RoomOut } from '../services/api';

const tipos = ['simple', 'doble', 'suite'];

export default function CreateReservation() {
  const navigate = useNavigate();
  const [rooms, setRooms] = useState<RoomOut[]>([]);
  const [loadingRooms, setLoadingRooms] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const [form, setForm] = useState({
    name: '',
    age: 18,
    fecha_inicio: '',
    fecha_fin: '',
    capacidad: 1,
    tipo: 'simple',
    room_id: '' as string,
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setForm((prev) => ({ ...prev, [name]: value }));
  };

  useEffect(() => {
    if (form.fecha_inicio && form.fecha_fin) {
      setLoadingRooms(true);
      const cap = form.capacidad;
      api.rooms
        .available(form.fecha_inicio, form.fecha_fin, form.tipo, cap)
        .then(setRooms)
        .catch(() => setRooms([]))
        .finally(() => setLoadingRooms(false));
    }
  }, [form.fecha_inicio, form.fecha_fin, form.tipo, form.capacidad]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    if (form.fecha_inicio >= form.fecha_fin) {
      setError('La fecha de inicio debe ser anterior a la fecha de fin');
      return;
    }
    if (form.age < 18) {
      setError('No se permiten menores de edad');
      return;
    }

    try {
      const payload = {
        name: form.name,
        age: form.age,
        fecha_inicio: form.fecha_inicio,
        fecha_fin: form.fecha_fin,
        capacidad: form.capacidad,
        tipo: form.tipo,
        room_id: form.room_id ? Number(form.room_id) : null,
      };
      await api.reservas.create(payload);
      setSuccess('Reserva creada exitosamente');
      setTimeout(() => navigate('/reservas'), 1500);
    } catch (err: any) {
      setError(err.message);
    }
  };

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-800">Nueva Reserva</h1>
        <p className="text-gray-500 text-sm mt-1">Completa los datos para crear una reserva</p>
      </div>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm">{error}</div>
      )}
      {success && (
        <div className="bg-green-50 border border-green-200 text-green-700 px-4 py-3 rounded-lg text-sm">{success}</div>
      )}

      <form onSubmit={handleSubmit} className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 space-y-5">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Nombre del cliente</label>
            <input
              type="text"
              name="name"
              value={form.name}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Edad</label>
            <input
              type="number"
              name="age"
              value={form.age}
              onChange={handleChange}
              min={18}
              max={120}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
              required
            />
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Fecha de entrada</label>
            <input
              type="date"
              name="fecha_inicio"
              value={form.fecha_inicio}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Fecha de salida</label>
            <input
              type="date"
              name="fecha_fin"
              value={form.fecha_fin}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
              required
            />
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Capacidad</label>
            <select
              name="capacidad"
              value={form.capacidad}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white"
            >
              {[1, 2, 3, 4].map((n) => (
                <option key={n} value={n}>
                  {n} {n === 1 ? 'persona' : 'personas'}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Tipo</label>
            <select
              name="tipo"
              value={form.tipo}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white"
            >
              {tipos.map((t) => (
                <option key={t} value={t} className="capitalize">
                  {t.charAt(0).toUpperCase() + t.slice(1)}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Habitación {rooms.length > 0 && `(${rooms.length} disp.)`}
            </label>
            <select
              name="room_id"
              value={form.room_id}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white"
              disabled={loadingRooms}
            >
              <option value="">Seleccionar (automática)</option>
              {rooms.map((r) => (
                <option key={r.id_habitacion} value={r.id_habitacion}>
                  #{r.numero} - {r.tipo} ({r.capacidad} pers.)
                </option>
              ))}
            </select>
          </div>
        </div>

        {!form.fecha_inicio || !form.fecha_fin ? (
          <div className="bg-blue-50 border border-blue-200 text-blue-700 px-4 py-3 rounded-lg text-sm">
            Selecciona las fechas para ver habitaciones disponibles
          </div>
        ) : rooms.length === 0 && !loadingRooms ? (
          <div className="bg-amber-50 border border-amber-200 text-amber-700 px-4 py-3 rounded-lg text-sm">
            No hay habitaciones disponibles para los filtros seleccionados
          </div>
        ) : null}

        <button
          type="submit"
          className="w-full bg-gradient-to-r from-indigo-600 to-purple-600 text-white py-2.5 rounded-lg font-medium hover:from-indigo-700 hover:to-purple-700 transition-all duration-200 shadow-md hover:shadow-lg"
        >
          Crear Reserva
        </button>
      </form>
    </div>
  );
}
