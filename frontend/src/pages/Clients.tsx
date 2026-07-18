import { useEffect, useState } from 'react';
import { api, type ClientOut } from '../services/api';

export default function Clients() {
  const [clients, setClients] = useState<ClientOut[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filters, setFilters] = useState({ name: '', age: '' });

  const load = (f: { name: string; age: string }) => {
    setLoading(true);
    setError('');
    const params: { name?: string; age?: number } = {};
    if (f.name) params.name = f.name;
    if (f.age) params.age = Number(f.age);
    api.clients
      .list(params)
      .then(setClients)
      .catch(() => setError('Error al cargar clientes'))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    load({ name: '', age: '' });
  }, []);

  const handleFilter = (e: React.FormEvent) => {
    e.preventDefault();
    load(filters);
  };

  const handleClear = () => {
    setFilters({ name: '', age: '' });
    load({ name: '', age: '' });
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-800">Clientes</h1>
        <p className="text-gray-500 text-sm mt-1">{clients.length} cliente{clients.length !== 1 ? 's' : ''} registrado{clients.length !== 1 ? 's' : ''}</p>
      </div>

      <form onSubmit={handleFilter} className="bg-white rounded-xl shadow-sm border border-gray-100 p-4">
        <div className="flex flex-col sm:flex-row gap-3">
          <input
            type="text"
            placeholder="Buscar por nombre..."
            value={filters.name}
            onChange={(e) => setFilters((p) => ({ ...p, name: e.target.value }))}
            className="flex-1 px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
          />
          <input
            type="number"
            placeholder="Edad"
            value={filters.age}
            onChange={(e) => setFilters((p) => ({ ...p, age: e.target.value }))}
            min={0}
            max={120}
            className="w-full sm:w-28 px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all"
          />
          <button
            type="submit"
            className="px-5 py-2.5 bg-indigo-600 text-white rounded-lg font-medium hover:bg-indigo-700 transition-all duration-200 text-sm"
          >
            Filtrar
          </button>
          <button
            type="button"
            onClick={handleClear}
            className="px-5 py-2.5 bg-gray-200 text-gray-700 rounded-lg font-medium hover:bg-gray-300 transition-all duration-200 text-sm"
          >
            Limpiar
          </button>
        </div>
        {error && (
          <div className="mt-3 bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm">{error}</div>
        )}
      </form>

      {loading ? (
        <div className="flex items-center justify-center h-32">
          <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-indigo-600" />
        </div>
      ) : clients.length === 0 ? (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-12 text-center">
          <span className="text-5xl">👤</span>
          <p className="text-gray-500 mt-3 text-lg">No se encontraron clientes</p>
        </div>
      ) : (
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="bg-gray-50 text-left text-sm font-semibold text-gray-600">
                  <th className="px-6 py-3">ID</th>
                  <th className="px-6 py-3">Nombre</th>
                  <th className="px-6 py-3">Edad</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100">
                {clients.map((c) => (
                  <tr key={c.id_cliente} className="hover:bg-gray-50 transition-colors duration-150">
                    <td className="px-6 py-4 text-sm text-gray-500">#{c.id_cliente}</td>
                    <td className="px-6 py-4 text-sm font-medium text-gray-800">{c.name}</td>
                    <td className="px-6 py-4 text-sm text-gray-600">{c.age} años</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
