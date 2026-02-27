import React, { useState } from 'react';
import { useRecommendations } from '@healthpulse/api-client';
import { RecommendationCard } from '@healthpulse/ui';

export default function RecommendationsPage() {
  const [filter, setFilter] = useState('active');
  const { data, isLoading } = useRecommendations(filter);

  return (
    <div className="p-6">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-content-primary">Recommandations</h1>
        <div className="inline-flex rounded-lg border border-edge-primary bg-surface-primary p-1">
          {['active', 'completed', 'all'].map((status) => (
            <button
              key={status}
              onClick={() => setFilter(status)}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors ${
                filter === status ? 'bg-primary-500 text-white' : 'text-content-secondary hover:bg-surface-tertiary'
              }`}
            >
              {status === 'active' ? 'Actives' : status === 'completed' ? 'Terminees' : 'Toutes'}
            </button>
          ))}
        </div>
      </div>

      {isLoading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {[1, 2, 3, 4].map((i) => <div key={i} className="animate-pulse bg-surface-tertiary rounded-lg h-40" />)}
        </div>
      ) : data?.data?.items && data.data.items.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {data.data.items.map((rec) => (
            <RecommendationCard key={rec.id} recommendation={rec} />
          ))}
        </div>
      ) : (
        <div className="text-center py-12">
          <p className="text-content-tertiary">Aucune recommandation {filter === 'active' ? 'active' : ''}.</p>
        </div>
      )}
    </div>
  );
}
