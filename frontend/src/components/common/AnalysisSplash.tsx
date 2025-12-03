import { useEffect, useState } from 'react';

const ANALYSIS_MESSAGES = [
  'Analyzing your ingredients',
  'Calculating nutritional values',
  'Identifying your meal',
  'Processing food data',
  'Almost there',
];

export const AnalysisSplash = () => {
  const [messageIndex, setMessageIndex] = useState(0);
  const [dots, setDots] = useState('');

  useEffect(() => {
    const messageInterval = setInterval(() => {
      setMessageIndex((prev) => (prev + 1) % ANALYSIS_MESSAGES.length);
    }, 4000);

    return () => clearInterval(messageInterval);
  }, []);

  useEffect(() => {
    const dotsInterval = setInterval(() => {
      setDots((prev) => {
        if (prev === '...') return '';
        return prev + '.';
      });
    }, 400);

    return () => clearInterval(dotsInterval);
  }, []);

  return (
    <div className="fixed inset-0 z-50 flex flex-col items-center justify-center bg-light-bg">
      <div className="flex-1 flex flex-col items-center justify-center">
        <img
          src="/assets/analysis_splash.gif"
          alt="Analyzing..."
          className="max-w-xs md:max-w-sm lg:max-w-md mb-8"
        />

        <div className="h-8 flex items-center justify-center">
          <p className="text-lg md:text-xl font-medium text-gray-700">
            {ANALYSIS_MESSAGES[messageIndex]}
            <span className="inline-block w-6 text-left">{dots}</span>
          </p>
        </div>
      </div>

      <footer className="pb-8 px-6 text-center max-w-md">
        <p className="text-xs text-gray-400 leading-relaxed">
          All values are approximate. AI analysis may not be 100% accurate.
          Please consult a nutritionist for dietary advice.
        </p>
      </footer>
    </div>
  );
};

export default AnalysisSplash;
