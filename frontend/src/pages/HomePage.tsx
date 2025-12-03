import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Layout from '../components/layout/Layout';
import { ImageUpload } from '../components/home';
import { useAnalysisStore } from '../store';
import { analysisService } from '../services';
import { AnalysisSplash } from '../components/common/AnalysisSplash';

const fileToBase64 = (file: File): Promise<string> => {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.readAsDataURL(file);
    reader.onload = () => resolve(reader.result as string);
    reader.onerror = (error) => reject(error);
  });
};

export default function HomePage() {
  const navigate = useNavigate();
  const { setCurrentAnalysis, addToHistory, isLoading, setLoading, error, setError } = useAnalysisStore();
  const [_selectedFile, setSelectedFile] = useState<File | null>(null);

  const handleImageSelected = async (file: File) => {
    setSelectedFile(file);
    setLoading(true);
    setError(null);

    try {
      const [result, imageBase64] = await Promise.all([
        analysisService.analyzeImage(file),
        fileToBase64(file),
      ]);

      const analysisWithImage = {
        ...result,
        imageBase64,
        id: typeof result.id === 'number' ? result.id : Date.now(),
        created_at: result.created_at || new Date().toISOString(),
      };

      setCurrentAnalysis(analysisWithImage);
      addToHistory(analysisWithImage);
      navigate('/results');
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to analyze image';
      setError(message);
    } finally {
      setLoading(false);
    }
  };

  if (isLoading) {
    return <AnalysisSplash />;
  }

  return (
    <Layout title="EatSight">
      <div className="min-h-[calc(100vh-200px)] flex flex-col items-center justify-center">
        <div className="w-full max-w-lg space-y-6">
          <div className="text-center mb-8">
            <h2 className="text-3xl font-bold mb-2">Analyze Your Food</h2>
            <p className="text-gray-600 dark:text-gray-400">
              Take a photo of your meal and get instant nutrition information
            </p>
          </div>

          {error && (
            <div className="bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-200 p-4 rounded-lg">
              {error}
            </div>
          )}

          <ImageUpload onImageSelected={handleImageSelected} isLoading={isLoading} />
        </div>
      </div>
    </Layout>
  );
}
