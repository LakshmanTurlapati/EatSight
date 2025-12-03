import { Link } from 'react-router-dom';
import { useAuthStore } from '../../store';
import Button from '../common/Button';

interface HeaderProps {
  title?: string;
}

export default function Header({ title = 'EatSight' }: HeaderProps) {
  const { user, logout } = useAuthStore();

  return (
    <header className="bg-white dark:bg-dark-card border-b border-gray-200 dark:border-gray-800 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
        <div className="flex items-center justify-between">
          <Link to="/" className="flex items-center gap-2">
            <img
              src="/assets/logo.png"
              alt="EatSight"
              className="h-10 w-auto rounded-lg"
            />
            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">{title}</h1>
          </Link>

          {user && (
            <div className="flex items-center gap-4">
              <span className="text-sm text-gray-600 dark:text-gray-400 hidden sm:inline">{user.email}</span>
              <Button variant="secondary" size="sm" onClick={logout}>
                Logout
              </Button>
            </div>
          )}
        </div>
      </div>
    </header>
  );
}
