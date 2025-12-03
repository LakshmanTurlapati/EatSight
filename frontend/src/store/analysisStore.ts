import { create } from 'zustand';
import type { Nutrition } from '../types';

const HISTORY_KEY = 'eatsight_history';

// Extended type to include base64 image
export interface AnalysisWithImage extends Nutrition {
  imageBase64?: string;
}

interface AnalysisStore {
  currentAnalysis: AnalysisWithImage | null;
  history: AnalysisWithImage[];
  isLoading: boolean;
  error: string | null;

  setCurrentAnalysis: (analysis: AnalysisWithImage | null) => void;
  setHistory: (history: AnalysisWithImage[]) => void;
  addToHistory: (analysis: AnalysisWithImage) => void;
  loadHistory: () => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  clearCurrent: () => void;
}

const loadHistoryFromStorage = (): AnalysisWithImage[] => {
  try {
    const stored = localStorage.getItem(HISTORY_KEY);
    return stored ? JSON.parse(stored) : [];
  } catch {
    return [];
  }
};

const saveHistoryToStorage = (history: AnalysisWithImage[]) => {
  try {
    localStorage.setItem(HISTORY_KEY, JSON.stringify(history));
  } catch (e) {
    console.error('Failed to save history to localStorage:', e);
  }
};

export const useAnalysisStore = create<AnalysisStore>((set, get) => ({
  currentAnalysis: null,
  history: loadHistoryFromStorage(),
  isLoading: false,
  error: null,

  setCurrentAnalysis: (analysis) => set({ currentAnalysis: analysis }),
  setHistory: (history) => {
    saveHistoryToStorage(history);
    set({ history });
  },
  addToHistory: (analysis) => {
    const newHistory = [analysis, ...get().history];
    saveHistoryToStorage(newHistory);
    set({ history: newHistory });
  },
  loadHistory: () => {
    const history = loadHistoryFromStorage();
    set({ history });
  },
  setLoading: (isLoading) => set({ isLoading }),
  setError: (error) => set({ error }),
  clearCurrent: () => set({ currentAnalysis: null }),
}));
