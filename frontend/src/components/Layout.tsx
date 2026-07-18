import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const navLinks = [
  { to: '/', label: 'Inicio', icon: '🏠' },
  { to: '/rooms', label: 'Habitaciones', icon: '🛏️' },
  { to: '/reservas', label: 'Reservas', icon: '📋' },
  { to: '/reservas/new', label: 'Nueva Reserva', icon: '➕' },
  { to: '/clientes', label: 'Clientes', icon: '👤' },
];

export default function Layout({ children }: { children: React.ReactNode }) {
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();

  const filteredNavLinks = navLinks.filter((link) => {
    if (!user) {
      return link.to === '/rooms' || link.to === '/reservas/new';
    }
    if (user.role !== 'admin' && link.to === '/clientes') {
      return false;
    }
    return true;
  });

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <div className="min-h-screen flex flex-col">
      <header className="bg-gradient-to-r from-indigo-700 to-purple-700 text-white shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <Link to="/" className="flex items-center gap-2 text-xl font-bold tracking-tight">
              <span className="text-2xl">🏨</span>
              <span>Hotel Paradise</span>
            </Link>
            {filteredNavLinks.length > 0 && (
              <nav className="hidden md:flex items-center gap-1">
                {filteredNavLinks.map((link) => {
                  const isActive = location.pathname === link.to;
                  return (
                    <Link
                      key={link.to}
                      to={link.to}
                      className={`flex items-center gap-1.5 px-3 py-2 rounded-lg text-sm font-medium transition-all duration-200 ${
                        isActive
                          ? 'bg-white/20 text-white shadow-sm'
                          : 'text-white/80 hover:text-white hover:bg-white/10'
                      }`}
                    >
                      <span>{link.icon}</span>
                      <span>{link.label}</span>
                    </Link>
                  );
                })}
              </nav>
            )}
            <div className="flex items-center gap-3">
              {user ? (
                <>
                  <span className="hidden sm:inline text-sm text-white/80">
                    <span className="font-medium text-white">{user.username}</span>
                  </span>
                  <button
                    onClick={handleLogout}
                    className="bg-white/15 hover:bg-white/25 text-white px-3 py-1.5 rounded-lg text-sm font-medium transition-all duration-200"
                  >
                    Salir
                  </button>
                </>
              ) : (
                <Link
                  to="/login"
                  className="bg-white/15 hover:bg-white/25 text-white px-4 py-1.5 rounded-lg text-sm font-medium transition-all duration-200"
                >
                  Iniciar Sesión
                </Link>
              )}
            </div>
          </div>
          {/* Mobile nav */}
          {filteredNavLinks.length > 0 && (
            <nav className="md:hidden flex overflow-x-auto gap-1 pb-2 -mx-4 px-4 scrollbar-hide">
              {filteredNavLinks.map((link) => {
                const isActive = location.pathname === link.to;
                return (
                  <Link
                    key={link.to}
                    to={link.to}
                    className={`flex-shrink-0 flex items-center gap-1 px-3 py-1.5 rounded-lg text-xs font-medium transition-all duration-200 ${
                      isActive
                        ? 'bg-white/20 text-white'
                        : 'text-white/70 hover:text-white hover:bg-white/10'
                    }`}
                  >
                    <span>{link.icon}</span>
                    <span>{link.label}</span>
                  </Link>
                );
              })}
            </nav>
          )}
        </div>
      </header>

      <main className="flex-1 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 w-full">
        {children}
      </main>

      <footer className="bg-gray-800 text-gray-400 text-center text-sm py-4 mt-auto">
        <div className="max-w-7xl mx-auto px-4">
          <p>&copy; {new Date().getFullYear()} Hotel Paradise. Todos los derechos reservados.</p>
        </div>
      </footer>
    </div>
  );
}
