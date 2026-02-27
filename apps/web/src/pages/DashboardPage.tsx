import React, { useState } from 'react';
import { useDashboard } from '@healthpulse/api-client';
import { HealthScoreGauge, MetricCard, PredictionCard, RecommendationCard } from '@healthpulse/ui';
import type { TimeRange } from '@healthpulse/types';

const timeRangeOptions: { value: TimeRange; label: string }[] = [
  { value: '24h', label: '24h' },
  { value: '7d', label: '7j' },
  { value: '30d', label: '30j' },
  { value: '90d', label: '3m' },
];

const metricIcons: Record<string, { icon: string; color: string }> = {
  sleep: { icon: '🌙', color: 'bg-indigo-100 dark:bg-indigo-900/30' },
  stress: { icon: '🧠', color: 'bg-orange-100 dark:bg-orange-900/30' },
  heart_rate: { icon: '❤️', color: 'bg-red-100 dark:bg-red-900/30' },
  activity: { icon: '🏃', color: 'bg-green-100 dark:bg-green-900/30' },
};

export default function DashboardPage() {
  const [timeRange, setTimeRange] = useState<TimeRange>('7d');
  const { data: dashboard, isLoading, error } = useDashboard(timeRange);

  if (isLoading) {
    return (
      <div className="p-6 space-y-6">
        <div className="animate-pulse">
          <div className="bg-surface-tertiary rounded-xl h-32 mb-6" />
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-6">
            {[1, 2, 3, 4].map((i) => <div key={i} className="bg-surface-tertiary rounded-lg h-28" />)}
          </div>
        </div>
      </div>
    );
  }

  if (error || !dashboard) {
    return (
      <div className="p-6">
        <div className="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-md p-4">
          <h3 className="text-sm font-medium text-red-800 dark:text-red-400">Erreur de chargement</h3>
          <p className="mt-2 text-sm text-red-700 dark:text-red-400">Impossible de charger le tableau de bord</p>
        </div>
      </div>
    );
  }

  return (
    <div className="p-6 space-y-6">
      {/* Welcome Banner */}
      <div className="bg-gradient-to-r from-primary-600 to-primary-800 rounded-xl p-6 text-white">
        <h2 className="text-xl font-bold">Bonjour!</h2>
        <p className="text-primary-100 mt-1">Here is your health summary for the last {timeRange}</p>
      </div>

      {/* Time Range Selector */}
      <div className="flex justify-end">
        <div className="inline-flex rounded-lg border border-edge-primary bg-surface-primary p-1">
          {timeRangeOptions.map((opt) => (
            <button
              key={opt.value}
              onClick={() => setTimeRange(opt.value)}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors ${
                timeRange === opt.value ? 'bg-primary-500 text-white' : 'text-content-secondary hover:bg-surface-tertiary'
              }`}
            >
              {opt.label}
            </button>
          ))}
        </div>
      </div>

      {/* Health Score */}
      <div className="bg-surface-primary rounded-xl border border-edge-primary p-6 flex items-center justify-center">
        <HealthScoreGauge score={dashboard.health_score} size="lg" />
      </div>

      {/* Metric Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {dashboard.metrics.map((metric) => {
          const config = metricIcons[metric.metric_type] || { icon: '📊', color: 'bg-surface-tertiary' };
          return (
            <MetricCard
              key={metric.metric_type}
              metric={metric}
              icon={<span className="text-xl">{config.icon}</span>}
              color={config.color}
            />
          );
        })}
      </div>

      {/* Bottom Section */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <div className="bg-surface-primary rounded-xl border border-edge-primary p-6">
            <h3 className="text-lg font-semibold text-content-primary mb-4">Predictions IA</h3>
            {dashboard.recent_predictions.length > 0 ? (
              <div className="space-y-3">
                {dashboard.recent_predictions.map((pred: any) => (
                  <PredictionCard key={pred.id} prediction={pred} />
                ))}
              </div>
            ) : (
              <p className="text-content-tertiary text-sm">Aucune prediction disponible. Synchronisez vos donnees pour commencer.</p>
            )}
          </div>
        </div>
        <div>
          <div className="bg-surface-primary rounded-xl border border-edge-primary p-6">
            <h3 className="text-lg font-semibold text-content-primary mb-4">Recommandations</h3>
            {dashboard.active_recommendations.length > 0 ? (
              <div className="space-y-3">
                {dashboard.active_recommendations.map((rec: any) => (
                  <RecommendationCard key={rec.id} recommendation={rec} />
                ))}
              </div>
            ) : (
              <p className="text-content-tertiary text-sm">Aucune recommandation active.</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
