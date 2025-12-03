import type { Nutrition } from '../../types';
import { DAILY_VALUES } from '../../types/nutrition';

interface NutritionLabelProps {
  nutrition: Nutrition;
}

function calculateDV(value: number, dailyValue: number): number {
  return Math.round((value / dailyValue) * 100);
}

export default function NutritionLabel({ nutrition }: NutritionLabelProps) {
  const fat = nutrition.total_fat;
  const saturatedFat = nutrition.total_saturated_fat || 0;
  const carbs = nutrition.total_carbs;
  const fiber = nutrition.total_fiber || 0;
  const sugar = nutrition.total_sugar || 0;
  const protein = nutrition.total_protein;
  const sodium = nutrition.total_sodium || 0;
  const cholesterol = nutrition.total_cholesterol || 0;
  const calories = nutrition.total_calories;

  return (
    <div className="bg-white dark:bg-dark-card border-2 border-black dark:border-gray-600 p-4 max-w-sm mx-auto font-sans">
      {/* Header */}
      <div className="border-b-8 border-black dark:border-gray-600 pb-1">
        <h2 className="text-3xl font-black tracking-tight">Nutrition Facts</h2>
      </div>

      {/* Serving info */}
      <div className="border-b border-black dark:border-gray-600 py-1">
        <p className="text-sm">
          <span className="font-bold">Serving Size</span> 1 serving
        </p>
      </div>

      {/* Amount per serving */}
      <div className="border-b-8 border-black dark:border-gray-600 py-1">
        <p className="text-xs font-bold">Amount per serving</p>
        <div className="flex justify-between items-end">
          <span className="text-3xl font-black">Calories</span>
          <span className="text-4xl font-black">{Math.round(calories)}</span>
        </div>
      </div>

      {/* % Daily Value header */}
      <div className="border-b border-black dark:border-gray-600 py-1 text-right">
        <p className="text-xs font-bold">% Daily Value*</p>
      </div>

      {/* Nutrients */}
      <div className="text-sm">
        {/* Total Fat */}
        <div className="flex justify-between border-b border-gray-300 dark:border-gray-600 py-1">
          <div>
            <span className="font-bold">Total Fat</span> {fat.toFixed(1)}g
          </div>
          <span className="font-bold">{calculateDV(fat, DAILY_VALUES.fat)}%</span>
        </div>

        {/* Saturated Fat */}
        <div className="flex justify-between border-b border-gray-300 dark:border-gray-600 py-1 pl-4">
          <div>
            Saturated Fat {saturatedFat.toFixed(1)}g
          </div>
          <span className="font-bold">{calculateDV(saturatedFat, DAILY_VALUES.saturatedFat)}%</span>
        </div>

        {/* Trans Fat */}
        <div className="border-b border-gray-300 dark:border-gray-600 py-1 pl-4">
          <span className="italic">Trans</span> Fat 0g
        </div>

        {/* Cholesterol */}
        <div className="flex justify-between border-b border-gray-300 dark:border-gray-600 py-1">
          <div>
            <span className="font-bold">Cholesterol</span> {Math.round(cholesterol)}mg
          </div>
          <span className="font-bold">{calculateDV(cholesterol, DAILY_VALUES.cholesterol)}%</span>
        </div>

        {/* Sodium */}
        <div className="flex justify-between border-b border-gray-300 dark:border-gray-600 py-1">
          <div>
            <span className="font-bold">Sodium</span> {Math.round(sodium)}mg
          </div>
          <span className="font-bold">{calculateDV(sodium, DAILY_VALUES.sodium)}%</span>
        </div>

        {/* Total Carbohydrate */}
        <div className="flex justify-between border-b border-gray-300 dark:border-gray-600 py-1">
          <div>
            <span className="font-bold">Total Carbohydrate</span> {carbs.toFixed(1)}g
          </div>
          <span className="font-bold">{calculateDV(carbs, DAILY_VALUES.carbs)}%</span>
        </div>

        {/* Dietary Fiber */}
        <div className="flex justify-between border-b border-gray-300 dark:border-gray-600 py-1 pl-4">
          <div>
            Dietary Fiber {fiber.toFixed(1)}g
          </div>
          <span className="font-bold">{calculateDV(fiber, DAILY_VALUES.fiber)}%</span>
        </div>

        {/* Total Sugars */}
        <div className="border-b border-gray-300 dark:border-gray-600 py-1 pl-4">
          Total Sugars {sugar.toFixed(1)}g
        </div>

        {/* Protein */}
        <div className="flex justify-between border-b-8 border-black dark:border-gray-600 py-1">
          <div>
            <span className="font-bold">Protein</span> {protein.toFixed(1)}g
          </div>
          <span className="font-bold">{calculateDV(protein, DAILY_VALUES.protein)}%</span>
        </div>
      </div>

      {/* Footer note */}
      <div className="pt-2">
        <p className="text-xs">
          * The % Daily Value (DV) tells you how much a nutrient in a serving of food contributes to a daily diet. 2,000 calories a day is used for general nutrition advice.
        </p>
      </div>
    </div>
  );
}
