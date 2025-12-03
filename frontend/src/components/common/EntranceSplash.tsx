import { useEffect, useState } from 'react';

interface EntranceSplashProps {
  onComplete: () => void;
  duration?: number;
}

export const EntranceSplash = ({ onComplete, duration = 3000 }: EntranceSplashProps) => {
  const [fadeOut, setFadeOut] = useState(false);

  useEffect(() => {
    const fadeTimer = setTimeout(() => {
      setFadeOut(true);
    }, duration - 500);

    const completeTimer = setTimeout(() => {
      onComplete();
    }, duration);

    return () => {
      clearTimeout(fadeTimer);
      clearTimeout(completeTimer);
    };
  }, [duration, onComplete]);

  return (
    <div
      className={`fixed inset-0 z-50 flex flex-col items-center justify-center bg-light-bg transition-opacity duration-500 ${
        fadeOut ? 'opacity-0' : 'opacity-100'
      }`}
    >
      <div className="flex-1 flex items-center justify-center">
        <img
          src="/assets/splash.gif"
          alt="EatSight"
          className="max-w-[256px] md:max-w-[307px] lg:max-w-[358px]"
        />
      </div>

      <footer className="pb-8 text-center">
        <p className="text-sm text-gray-500">
          Property of UTD | By Venkat L. Turlapati
        </p>
      </footer>
    </div>
  );
};

export default EntranceSplash;
