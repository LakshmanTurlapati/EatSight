import Card from '../common/Card';
import { formatGrams } from '../../utils/nutrition';
import type { Nutrition } from '../../types';

interface IngredientsListProps {
  nutrition: Nutrition;
}

export default function IngredientsList({ nutrition }: IngredientsListProps) {
  return (
    <Card>
      <h3 className="text-lg font-bold mb-4">Detected Ingredients</h3>
      <div className="space-y-3">
        {nutrition.ingredients.length > 0 ? (
          nutrition.ingredients.map((item) => (
            <div key={item.id} className="flex items-center justify-between pb-3 border-b border-gray-200 dark:border-gray-700 last:border-b-0 last:pb-0">
              <div>
                <p className="font-medium capitalize">{item.ingredient.name}</p>
                <p className="text-sm text-gray-600 dark:text-gray-400">
                  {Math.round(item.ingredient.calories_per_100g)} cal/100g
                </p>
              </div>
              <div className="text-right">
                <p className="font-medium">{Math.round((item.ingredient.calories_per_100g * item.grams) / 100)} cal</p>
                <p className="text-sm text-gray-600 dark:text-gray-400">{formatGrams(item.grams)}</p>
              </div>
            </div>
          ))
        ) : (
          <p className="text-gray-500 text-center py-4">No ingredients detected</p>
        )}
      </div>

      {(nutrition.cooking_loss > 0 || nutrition.added_oil_tsp > 0) && (
        <div className="mt-6 pt-4 border-t border-gray-200 dark:border-gray-700">
          <h4 className="font-medium mb-3">Adjustments</h4>
          <div className="space-y-2 text-sm">
            {nutrition.cooking_loss > 0 && (
              <p className="text-gray-600 dark:text-gray-400">
                Cooking loss: <span className="font-medium">{Math.round(nutrition.cooking_loss * 100)}%</span>
              </p>
            )}
            {nutrition.added_oil_tsp > 0 && (
              <p className="text-gray-600 dark:text-gray-400">
                Added oil: <span className="font-medium">{nutrition.added_oil_tsp.toFixed(1)} tsp</span>
              </p>
            )}
            {nutrition.added_sodium_mg > 0 && (
              <p className="text-gray-600 dark:text-gray-400">
                Added sodium: <span className="font-medium">{Math.round(nutrition.added_sodium_mg)} mg</span>
              </p>
            )}
          </div>
        </div>
      )}
    </Card>
  );
}
