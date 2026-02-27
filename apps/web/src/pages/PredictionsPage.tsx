import React from 'react';
import { usePredictions } from '@healthpulse/api-client';
import { PredictionCard } from '@healthpulse/ui';

export default function PredictionsPage() {
  const { data, isLoading } = usePredictions();

  return (
    <div className="p-6">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-content-primary">Predictions IA</h1>
      </div>

      {isLoading ? (
        <div className="space-y-4">
          {[1, 2, 3].map((i) => <div key={i} className="animate-pulse bg-surface-tertiary rounded-lg h-32" />)}
        </div>
      ) : data?.data?.items && data.data.items.length > 0 ? (
        <div className="space-y-4">
          {data.data.items.map((pred) => (
            <PredictionCard key={pred.id} prediction={pred} />
          ))}
        </div>
      ) : (
        <div className="text-center py-12">
          <p className="text-content-tertiary">Aucune prediction disponible.</p>
          <p className="text-content-tertiary text-sm mt-1">Sync your health data to generate predictions.</p>
        </div>
      )}
    </div>
  );
}
