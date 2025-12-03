import api from './api';
import type { Ingredient } from '../types';

export const ingredientService = {
  async searchIngredients(query: string): Promise<Ingredient[]> {
    const response = await api.get('/api/ingredients/search', {
      params: { q: query },
    });
    return response.data;
  },

  async listIngredients(skip: number = 0, limit: number = 100): Promise<Ingredient[]> {
    const response = await api.get('/api/ingredients', {
      params: { skip, limit },
    });
    return response.data;
  },
};
