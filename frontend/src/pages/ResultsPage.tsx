import { useNavigate } from 'react-router-dom';
import { useEffect } from 'react';
import Layout from '../components/layout/Layout';
import { NutritionSummary, NutritionChart, NutritionLabel, HealthSummary, IngredientsList } from '../components/results';
import { Button } from '../components/common';
import { useAnalysisStore } from '../store';
import Loading from '../components/common/Loading';
import { API_URL } from '../utils/constants';

export default function ResultsPage() {
  const navigate = useNavigate();
  const { currentAnalysis } = useAnalysisStore();

  useEffect(() => {
    if (!currentAnalysis) {
      navigate('/');
      return;
    }
  }, [currentAnalysis, navigate]);

  if (!currentAnalysis) {
    return <Loading />;
  }

  return (
    <Layout title="Nutrition Results">
      <div className="space-y-6">
        {/* Food Image with Dish Info */}
        {(currentAnalysis.imageBase64 || currentAnalysis.image_path) && (
          <div className="bg-white dark:bg-dark-card rounded-lg overflow-hidden">
            <img
              src={currentAnalysis.imageBase64 || `${API_URL}/uploads/${currentAnalysis.image_path}`}
              alt="Analyzed food"
              className="w-full h-auto max-h-96 object-cover"
            />
            {(currentAnalysis.dish_name || currentAnalysis.cuisine) && (
              <div className="p-4 border-t border-gray-200 dark:border-gray-700">
                {currentAnalysis.dish_name && (
                  <h2 className="text-2xl font-bold text-gray-900 dark:text-white">
                    {currentAnalysis.dish_name}
                  </h2>
                )}
                {currentAnalysis.cuisine && (
                  <p className="text-gray-500 dark:text-gray-400 mt-1">
                    {currentAnalysis.cuisine} Cuisine
                  </p>
                )}
              </div>
            )}
          </div>
        )}

        {/* Quick Macro Summary */}
        <NutritionSummary nutrition={currentAnalysis} />

        {/* FDA-style Nutrition Label and Health Summary side by side on larger screens */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <NutritionLabel nutrition={currentAnalysis} />
          <div className="space-y-6">
            <HealthSummary nutrition={currentAnalysis} />
            <NutritionChart nutrition={currentAnalysis} />
          </div>
        </div>

        {/* Ingredients List */}
        <IngredientsList nutrition={currentAnalysis} />

        <div className="flex gap-4">
          <Button fullWidth onClick={() => navigate('/')}>
            Analyze Another Image
          </Button>
        </div>
      </div>
    </Layout>
  );
}
