import { create } from 'zustand';
import { THEME_KEY } from '../utils/constants';

type Theme = 'light' | 'dark';

interface ThemeStore {
  theme: Theme;
  setTheme: (theme: Theme) => void;
  toggleTheme: () => void;
  initTheme: () => void;
}

export const useThemeStore = create<ThemeStore>((set, get) => ({
  theme: 'light',

  setTheme: (theme: Theme) => {
    localStorage.setItem(THEME_KEY, theme);

    const root = document.documentElement;
    if (theme === 'dark') {
      root.classList.add('dark');
    } else {
      root.classList.remove('dark');
    }

    set({ theme });
  },

  toggleTheme: () => {
    const current = get().theme;
    const newTheme = current === 'dark' ? 'light' : 'dark';
    get().setTheme(newTheme);
  },

  initTheme: () => {
    const stored = localStorage.getItem(THEME_KEY) as Theme | null;
    const theme = stored || 'light';

    const root = document.documentElement;
    if (theme === 'dark') {
      root.classList.add('dark');
    } else {
      root.classList.remove('dark');
    }

    set({ theme });
  },
}));
