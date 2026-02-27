import React from 'react';
import type { HealthScore } from '@healthpulse/types';
import { getHealthScoreColor } from '@healthpulse/utils';

interface HealthScoreGaugeProps {
  score: HealthScore;
  size?: 'sm' | 'md' | 'lg';
}

export function HealthScoreGauge({ score, size = 'md' }: HealthScoreGaugeProps) {
  const dimensions = { sm: 96, md: 160, lg: 224 };
  const dim = dimensions[size];
  const radius = (dim - 16) / 2;
  const circumference = 2 * Math.PI * radius;
  const dashOffset = circumference - (score.overall / 100) * circumference;
  const color = getHealthScoreColor(score.overall);

  return (
    <div className="relative inline-flex items-center justify-center" style={{ width: dim, height: dim }}>
      <svg width={dim} height={dim} className="-rotate-90">
        <circle cx={dim / 2} cy={dim / 2} r={radius} fill="none" stroke="#E5E7EB" strokeWidth={8} />
        <circle
          cx={dim / 2} cy={dim / 2} r={radius}
          fill="none" stroke={color} strokeWidth={8}
          strokeDasharray={circumference}
          strokeDashoffset={dashOffset}
          strokeLinecap="round"
          className="transition-all duration-1000 ease-out"
        />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="text-3xl font-bold" style={{ color }}>{Math.round(score.overall)}</span>
        <span className="text-xs text-gray-500">Health Score</span>
      </div>
    </div>
  );
}
