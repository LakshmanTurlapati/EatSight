import Card from '../common/Card';
import { calculateMacroPercentages, formatGrams } from '../../utils/nutrition';
import type { Nutrition } from '../../types';

interface NutritionSummaryProps {
  nutrition: Nutrition;
}

export default function NutritionSummary({ nutrition }: NutritionSummaryProps) {
  const percentages = calculateMacroPercentages(nutrition);

  return (
    <div className="grid grid-cols-2 gap-2">
      <Card padded={false} className="p-3 flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-500 text-xs mb-1">Total Calories</p>
          <p className="text-2xl font-bold text-black dark:text-white">{Math.round(nutrition.total_calories)}</p>
          <p className="text-gray-400 text-xs mt-1">kcal</p>
        </div>
      </Card>

      <Card padded={false} className="p-3 flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-500 text-xs mb-1">Protein</p>
          <p className="text-2xl font-bold text-black dark:text-white">{formatGrams(nutrition.total_protein)}</p>
          <p className="text-gray-400 text-xs mt-1">{percentages.protein}%</p>
        </div>
      </Card>

      <Card padded={false} className="p-3 flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-500 text-xs mb-1">Carbs</p>
          <p className="text-2xl font-bold text-black dark:text-white">{formatGrams(nutrition.total_carbs)}</p>
          <p className="text-gray-400 text-xs mt-1">{percentages.carbs}%</p>
        </div>
      </Card>

      <Card padded={false} className="p-3 flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-500 text-xs mb-1">Fat</p>
          <p className="text-2xl font-bold text-black dark:text-white">{formatGrams(nutrition.total_fat)}</p>
          <p className="text-gray-400 text-xs mt-1">{percentages.fat}%</p>
        </div>
      </Card>
    </div>
  );
}
