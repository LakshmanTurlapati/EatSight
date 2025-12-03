import { Link, useLocation } from 'react-router-dom';
import { Home, History, Info } from 'lucide-react';
import clsx from 'clsx';

export default function Navigation() {
  const location = useLocation();

  const links = [
    { path: '/', icon: Home, label: 'Home' },
    { path: '/history', icon: History, label: 'History' },
    { path: '/about', icon: Info, label: 'About' },
  ];

  return (
    <nav className="fixed bottom-0 left-0 right-0 bg-white dark:bg-dark-card border-t border-gray-200 dark:border-gray-800 md:hidden">
      <div className="flex items-center justify-around">
        {links.map(({ path, icon: Icon, label }) => (
          <Link
            key={path}
            to={path}
            className={clsx(
              'flex-1 py-3 px-2 text-center transition-colors',
              location.pathname === path
                ? 'text-primary border-t-2 border-primary'
                : 'text-gray-600 dark:text-gray-400'
            )}
          >
            <Icon className="w-6 h-6 mx-auto mb-1" />
            <span className="text-xs font-medium">{label}</span>
          </Link>
        ))}
      </div>
    </nav>
  );
}
