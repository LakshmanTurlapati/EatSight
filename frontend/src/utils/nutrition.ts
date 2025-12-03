import type { Nutrition, MacroDistribution } from '../types';

export const calculateMacroPercentages = (nutrition: Nutrition): MacroDistribution => {
  const proteinCals = nutrition.total_protein * 4;
  const carbsCals = nutrition.total_carbs * 4;
  const fatCals = nutrition.total_fat * 9;
  const totalCals = proteinCals + carbsCals + fatCals;

  if (totalCals === 0) {
    return { protein: 0, carbs: 0, fat: 0 };
  }

  return {
    protein: Math.round((proteinCals / totalCals) * 100),
    carbs: Math.round((carbsCals / totalCals) * 100),
    fat: Math.round((fatCals / totalCals) * 100),
  };
};

export const formatCalories = (calories: number): string => {
  return Math.round(calories).toString();
};

export const formatGrams = (grams: number): string => {
  return Math.round(grams * 10) / 10 + 'g';
};

export const formatDate = (dateString: string): string => {
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
};
