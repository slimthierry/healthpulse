import React from 'react';
import type { TrendDirection } from '@healthpulse/types';
import { TREND_LABELS } from '@healthpulse/types';
import { trendColors } from '@healthpulse/utils';

interface TrendIndicatorProps {
  trend: TrendDirection;
  changePercent: number;
  showLabel?: boolean;
}

export function TrendIndicator({ trend, changePercent, showLabel = true }: TrendIndicatorProps) {
  const colors = trendColors[trend];
  const arrow = trend === 'increasing' ? '\u2191' : trend === 'decreasing' ? '\u2193' : '\u2192';
  const sign = changePercent >= 0 ? '+' : '';

  return (
    <span className={`inline-flex items-center gap-1 text-sm font-medium ${colors.text}`}>
      <span>{arrow}</span>
      <span>{sign}{changePercent.toFixed(1)}%</span>
      {showLabel && <span className="text-xs text-gray-500">({TREND_LABELS[trend]})</span>}
    </span>
  );
}
