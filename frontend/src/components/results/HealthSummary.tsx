import Card from '../common/Card';
import type { Nutrition } from '../../types';

interface HealthSummaryProps {
  nutrition: Nutrition;
}

export default function HealthSummary({ nutrition }: HealthSummaryProps) {
  if (!nutrition.health_summary) {
    return null;
  }

  return (
    <Card>
      <div className="flex items-start gap-4">
        <div className="flex-shrink-0">
          <div className="w-12 h-12 rounded-full bg-green-100 dark:bg-green-900/30 flex items-center justify-center">
            <svg
              className="w-6 h-6 text-green-600 dark:text-green-400"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
              />
            </svg>
          </div>
        </div>
        <div className="flex-1">
          <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
            Health Insights
          </h3>
          <p className="text-gray-600 dark:text-gray-300 leading-relaxed">
            {nutrition.health_summary}
          </p>
        </div>
      </div>
    </Card>
  );
}
