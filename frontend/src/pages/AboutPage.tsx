import Layout from '../components/layout/Layout';
import { Github, Globe } from 'lucide-react';

export default function AboutPage() {
  return (
    <Layout title="About">
      <div className="min-h-[calc(100vh-200px)] flex flex-col items-center justify-center">
        <div className="max-w-md text-center space-y-8">
          <div className="flex flex-col items-center space-y-4">
            <img
              src="/assets/logo.png"
              alt="EatSight Logo"
              className="w-[115px] h-[115px] rounded-2xl"
            />
            <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
              EatSight
            </h1>
            <p className="text-sm text-gray-500 dark:text-gray-400">
              Version 0.6.8
            </p>
          </div>

          <p className="text-gray-600 dark:text-gray-300 leading-relaxed">
            EatSight uses AI to analyze your food photos and provide instant
            nutritional information. Simply take a photo of your meal and get
            detailed insights about calories, macronutrients, and ingredients.
          </p>

          <div className="space-y-4 pt-4">
            <p className="text-gray-700 dark:text-gray-200 font-medium">
              By Lakshman Turlapati
            </p>

            <div className="flex flex-col items-center space-y-3">
              <a
                href="https://github.com/LakshmanTurlapati/EatSight"
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-2 text-gray-600 dark:text-gray-400 hover:text-primary transition-colors"
              >
                <Github className="w-5 h-5" />
                <span>GitHub Repository</span>
              </a>

              <a
                href="https://www.audienclature.com"
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center gap-2 text-gray-600 dark:text-gray-400 hover:text-primary transition-colors"
              >
                <Globe className="w-5 h-5" />
                <span>www.audienclature.com</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
}
