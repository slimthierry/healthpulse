import React from 'react';
import type { MetricSummary } from '@healthpulse/types';
import { METRIC_LABELS } from '@healthpulse/types';
import { formatMetricValue } from '@healthpulse/utils';
import { TrendIndicator } from './TrendIndicator';

interface MetricCardProps {
  metric: MetricSummary;
  icon: React.ReactNode;
  color: string;
  onClick?: () => void;
}

export function MetricCard({ metric, icon, color, onClick }: MetricCardProps) {
  return (
    <div
      className="relative overflow-hidden bg-white rounded-lg shadow-sm border border-gray-100 p-5 hover:shadow-md transition-shadow cursor-pointer"
      onClick={onClick}
    >
      <div className="flex items-center justify-between">
        <div className="flex-1">
          <p className="text-sm font-medium text-gray-600">{METRIC_LABELS[metric.metric_type]}</p>
          <p className="text-2xl font-bold text-gray-900 mt-1">
            {formatMetricValue(metric.current_value, metric.unit)}
          </p>
          <div className="mt-2">
            <TrendIndicator trend={metric.trend} changePercent={metric.change_percent} />
          </div>
        </div>
        <div className={`p-3 rounded-full ${color}`}>{icon}</div>
      </div>
    </div>
  );
}
