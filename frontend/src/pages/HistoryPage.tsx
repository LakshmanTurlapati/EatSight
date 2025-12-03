import { useNavigate } from 'react-router-dom';
import { useAnalysisStore } from '../store';
import Layout from '../components/layout/Layout';
import Card from '../components/common/Card';
import { formatDate } from '../utils/nutrition';

export default function HistoryPage() {
  const navigate = useNavigate();
  const { history, setCurrentAnalysis } = useAnalysisStore();

  return (
    <Layout title="Analysis History">
      <div className="space-y-4">
        <div className="mb-6">
          <h2 className="text-2xl font-bold">Your Analyses</h2>
          <p className="text-gray-600 dark:text-gray-400">{history.length} total analyses</p>
        </div>

        {history.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {history.map((analysis, index) => (
              <Card
                key={analysis.id || index}
                className="cursor-pointer hover:shadow-md transition-shadow"
                padded={false}
              >
                <div
                  onClick={() => {
                    setCurrentAnalysis(analysis);
                    navigate('/results');
                  }}
                >
                  {analysis.imageBase64 && (
                    <img
                      src={analysis.imageBase64}
                      alt="Analysis"
                      className="w-full h-40 object-cover"
                    />
                  )}
                  <div className="p-4">
                    {analysis.dish_name && (
                      <p className="font-medium text-gray-900 dark:text-white mb-1 truncate">
                        {analysis.dish_name}
                      </p>
                    )}
                    <p className="text-lg font-bold text-primary mb-1">
                      {Math.round(analysis.total_calories)} cal
                    </p>
                    <p className="text-sm text-gray-600 dark:text-gray-400">
                      {formatDate(analysis.created_at)}
                    </p>
                    <p className="text-xs text-gray-500 mt-2">
                      P: {analysis.total_protein.toFixed(0)}g | C: {analysis.total_carbs.toFixed(0)}g | F: {analysis.total_fat.toFixed(0)}g
                    </p>
                  </div>
                </div>
              </Card>
            ))}
          </div>
        ) : (
          <Card>
            <div className="text-center py-12">
              <p className="text-gray-600 dark:text-gray-400 mb-4">No analyses yet</p>
              <button
                onClick={() => navigate('/')}
                className="text-primary hover:underline font-medium"
              >
                Analyze your first meal
              </button>
            </div>
          </Card>
        )}
      </div>
    </Layout>
  );
}
