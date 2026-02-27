import React from 'react';
import type { Recommendation } from '@healthpulse/types';

interface RecommendationCardProps {
  recommendation: Recommendation;
  onComplete?: (id: string) => void;
  onDismiss?: (id: string) => void;
}

const difficultyColors: Record<string, string> = {
  easy: 'bg-green-100 text-green-700',
  moderate: 'bg-yellow-100 text-yellow-700',
  challenging: 'bg-red-100 text-red-700',
};

export function RecommendationCard({ recommendation, onComplete, onDismiss }: RecommendationCardProps) {
  return (
    <div className="bg-white rounded-lg border border-gray-200 p-4 hover:shadow-md transition-shadow">
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <div className="flex items-center gap-2">
            <h4 className="text-sm font-semibold text-gray-900">{recommendation.title}</h4>
            {recommendation.difficulty_level && (
              <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${difficultyColors[recommendation.difficulty_level] || 'bg-gray-100 text-gray-700'}`}>
                {recommendation.difficulty_level}
              </span>
            )}
          </div>
          <p className="text-sm text-gray-600 mt-1">{recommendation.description}</p>
        </div>
      </div>
      {recommendation.duration_suggestion && (
        <p className="text-xs text-blue-600 mt-2">Duree suggeree: {recommendation.duration_suggestion}</p>
      )}
      <div className="flex items-center gap-2 mt-3 pt-3 border-t border-gray-100">
        {onComplete && (
          <button
            onClick={() => onComplete(recommendation.id)}
            className="flex-1 py-1.5 px-3 text-xs font-medium text-white bg-green-600 rounded-md hover:bg-green-700 transition-colors"
          >
            Fait aujourd'hui
          </button>
        )}
        {onDismiss && (
          <button
            onClick={() => onDismiss(recommendation.id)}
            className="py-1.5 px-3 text-xs font-medium text-gray-600 bg-gray-100 rounded-md hover:bg-gray-200 transition-colors"
          >
            Ignorer
          </button>
        )}
      </div>
    </div>
  );
}
