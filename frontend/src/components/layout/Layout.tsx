import { ReactNode, useEffect } from 'react';
import Navigation from './Navigation';
import { useThemeStore } from '../../store';

interface LayoutProps {
  children: ReactNode;
  title?: string;
}

export default function Layout({ children, title: _title }: LayoutProps) {
  const { initTheme } = useThemeStore();

  useEffect(() => {
    initTheme();
  }, [initTheme]);

  return (
    <div className="min-h-screen bg-white dark:bg-black text-gray-900 dark:text-white transition-colors">
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 pb-24 md:pb-8">
        {children}
      </main>
      <Navigation />
    </div>
  );
}
