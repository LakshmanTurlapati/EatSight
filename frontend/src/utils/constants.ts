// Auto-detect API URL based on current hostname (for local network access)
const getApiUrl = () => {
  if (import.meta.env.VITE_API_URL) {
    return import.meta.env.VITE_API_URL;
  }
  // In production (HTTPS), use same origin (frontend and backend on same host)
  if (typeof window !== 'undefined' && window.location.protocol === 'https:') {
    return window.location.origin;
  }
  // Local development - use port 8000
  const hostname = typeof window !== 'undefined' ? window.location.hostname : 'localhost';
  return `http://${hostname}:8000`;
};

export const API_URL = getApiUrl();

export const THEME_KEY = 'eatsight_theme';
export const TOKEN_KEY = 'eatsight_token';

export const COLORS = {
  primary: '#333333',
  success: '#6B8E6B',
  error: '#C47070',
  warning: '#C9A756',
  info: '#6B8FA3',
};

export const DARK_THEME = {
  bg: '#000000',
  card: '#0D1117',
  border: '#30363D',
  text: '#FFFFFF',
  textSecondary: '#8B949E',
};

export const LIGHT_THEME = {
  bg: '#F8F8F8',
  card: '#FFFFFF',
  border: '#E0E0E0',
  text: '#333333',
  textSecondary: '#666666',
};

export const MACRONUTRIENT_COLORS = {
  protein: '#7B8FA8',  // slate blue
  carbs: '#7FA37F',    // sage
  fat: '#C4956B',      // terracotta
};
