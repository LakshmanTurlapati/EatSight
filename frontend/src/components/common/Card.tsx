import { ReactNode } from 'react';
import clsx from 'clsx';

interface CardProps {
  children: ReactNode;
  className?: string;
  padded?: boolean;
}

export default function Card({ children, className, padded = true }: CardProps) {
  return (
    <div
      className={clsx(
        'bg-white dark:bg-dark-card rounded-lg shadow-sm border border-gray-200 dark:border-gray-800',
        padded && 'p-4 sm:p-6',
        className
      )}
    >
      {children}
    </div>
  );
}
