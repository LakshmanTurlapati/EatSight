export interface Ingredient {
  id: number;
  name: string;
  calories_per_100g: number;
  protein_g: number;
  carbs_g: number;
  fat_g: number;
  fiber_g?: number;
  sugar_g?: number;
  saturated_fat_g?: number;
  sodium_mg?: number;
  cholesterol_mg?: number;
}

export interface AnalysisIngredient {
  id: number;
  grams: number;
  ingredient: Ingredient;
}

export interface Nutrition {
  id: number;
  user_id?: number;
  image_path: string;
  dish_name?: string;
  cuisine?: string;
  total_calories: number;
  total_protein: number;
  total_carbs: number;
  total_fat: number;
  total_fiber?: number;
  total_sugar?: number;
  total_saturated_fat?: number;
  total_sodium?: number;
  total_cholesterol?: number;
  cooking_loss: number;
  added_oil_tsp: number;
  added_sodium_mg: number;
  health_summary?: string;
  created_at: string;
  ingredients: AnalysisIngredient[];
}

export interface MacroDistribution {
  protein: number;
  carbs: number;
  fat: number;
}

// FDA Daily Values for percentage calculations (2000 calorie diet)
export const DAILY_VALUES = {
  calories: 2000,
  fat: 78,
  saturatedFat: 20,
  carbs: 275,
  fiber: 28,
  protein: 50,
  sodium: 2300,
  cholesterol: 300,
} as const;
