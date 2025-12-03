import api from './api';
import type { Nutrition } from '../types';

export const analysisService = {
  async analyzeImage(file: File): Promise<Nutrition> {
    const formData = new FormData();
    formData.append('file', file);

    const response = await api.post('/api/analysis/analyze', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });

    return response.data;
  },

  async getHistory(skip: number = 0, limit: number = 50): Promise<Nutrition[]> {
    const response = await api.get('/api/analysis/history', {
      params: { skip, limit },
    });
    return response.data;
  },

  async getAnalysis(analysisId: number): Promise<Nutrition> {
    const response = await api.get(`/api/analysis/${analysisId}`);
    return response.data;
  },
};
