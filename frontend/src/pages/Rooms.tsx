import { useState } from 'react';
import { api, type RoomOut } from '../services/api';

export default function Rooms() {
  const [rooms, setRooms] = useState<RoomOut[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [searched, setSearched] = useState(false);

  const [filters, setFilters] = useState({
    entrada: '',
    salida: '',
    tipo: '',
    capacidad: '' as string,
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFilters((prev) => ({ ...prev, [name]: value }));
  };

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    if (!filters.entrada || !filters.salida) {
      setError('Debes seleccionar fecha de entrada y salida');
      return;
    }
    if (filters.entrada >= filters.salida) {
      setError('La fecha de entrada debe ser anterior a la fecha de salida');
      return;
    }
    setLoading(true);
    setSearched(true);
    try {
      const data = await api.rooms.available(
        filters.entrada,
        filters.salida,
        filters.tipo || undefined,
        filters.capacidad ? Number(filters.capacidad) : undefined,
      );
      setRooms(data);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const roomTypeIcon: Record<string, string> = {
    simple: '🛌',
    doble: '🛏️🛏️',
    suite: '💎',
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-800">Disponibilidad de Habitaciones</h1>
        <p className="text-gray-500 text-sm mt-1">Busca habitaciones disponibles por fecha</p>
      </div>

      <form onSubmit={handleSearch} className="bg-white rounded-xl shadow-sm border border-gray-100 p-6">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Entrada</label>
            <input
              type="date"
              name="entrada"
              value={filters.entrada}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Salida</label>
            <input
              type="date"
              name="salida"
              value={filters.salida}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Tipo</label>
            <select
              name="tipo"
              value={filters.tipo}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white"
            >
              <option value="">Todos</option>
              <option value="simple">Simple</option>
              <option value="doble">Doble</option>
              <option value="suite">Suite</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Capacidad mín.</label>
            <select
              name="capacidad"
              value={filters.capacidad}
              onChange={handleChange}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all bg-white"
            >
              <option value="">Cualquiera</option>
              {[1, 2, 3, 4].map((n) => (
                <option key={n} value={n}>
                  {n}+ {n === 1 ? 'persona' : 'personas'}
                </option>
              ))}
            </select>
          </div>
        </div>
        <button
          type="submit"
          className="mt-4 w-full bg-gradient-to-r from-indigo-600 to-purple-600 text-white py-2.5 rounded-lg font-medium hover:from-indigo-700 hover:to-purple-700 transition-all duration-200 shadow-md hover:shadow-lg"
        >
          {loading ? 'Buscando...' : 'Buscar Disponibilidad'}
        </button>
        {error && (
          <div className="mt-4 bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm">
            {error}
          </div>
        )}
      </form>

      {loading && (
        <div className="flex items-center justify-center h-32">
          <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-indigo-600" />
        </div>
      )}

      {!loading && searched && (
        <>
          {rooms.length === 0 ? (
            <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-12 text-center">
              <span className="text-5xl">🏠</span>
              <p className="text-gray-500 mt-3 text-lg">No hay habitaciones disponibles</p>
              <p className="text-gray-400 text-sm mt-1">Prueba con otras fechas o filtros</p>
            </div>
          ) : (
            <div>
              <h2 className="text-lg font-semibold text-gray-700 mb-3">
                {rooms.length} habitación{rooms.length !== 1 ? 'es' : ''} disponible{rooms.length !== 1 ? 's' : ''}
              </h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                {rooms.map((room) => (
                  <div
                    key={room.id_habitacion}
                    className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 hover:shadow-md hover:border-indigo-200 transition-all duration-200"
                  >
                    <div className="text-3xl mb-2">{roomTypeIcon[room.tipo] || '🛏️'}</div>
                    <h3 className="text-lg font-semibold text-gray-800 capitalize">
                      {room.tipo} - #{room.numero}
                    </h3>
                    <div className="flex items-center gap-2 mt-2 text-sm text-gray-600">
                      <span>Capacidad:</span>
                      <span className="font-medium text-gray-800">{room.capacidad} personas</span>
                    </div>
                    <span className="inline-block mt-3 text-xs font-medium bg-green-100 text-green-800 px-2.5 py-0.5 rounded-full border border-green-200">
                      Disponible
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}

      {!searched && !loading && (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-12 text-center">
          <span className="text-5xl">🔍</span>
          <p className="text-gray-500 mt-3 text-lg">Selecciona las fechas y busca disponibilidad</p>
        </div>
      )}
    </div>
  );
}
