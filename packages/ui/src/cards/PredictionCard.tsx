import React from 'react';
import type { Prediction } from '@healthpulse/types';
import { RISK_COLORS } from '@healthpulse/types';

interface PredictionCardProps {
  prediction: Prediction;
  onClick?: () => void;
}

export function PredictionCard({ prediction, onClick }: PredictionCardProps) {
  const riskColor = RISK_COLORS[prediction.overall_risk_level];

  return (
    <div
      className="bg-white rounded-lg border border-gray-200 p-4 hover:shadow-md transition-shadow cursor-pointer"
      onClick={onClick}
    >
      <div className="flex items-start justify-between mb-2">
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded-full" style={{ backgroundColor: riskColor }} />
          <span className="text-xs text-gray-500">{prediction.prediction_date}</span>
        </div>
        <span className="text-xs font-medium px-2 py-0.5 rounded-full" style={{ backgroundColor: riskColor + '20', color: riskColor }}>
          {prediction.overall_risk_level}
        </span>
      </div>
      <p className="text-sm text-gray-900 line-clamp-3">{prediction.ai_summary}</p>
      {prediction.key_insights && prediction.key_insights.length > 0 && (
        <div className="mt-2 flex flex-wrap gap-1">
          {prediction.key_insights.slice(0, 3).map((insight, i) => (
            <span key={i} className="text-xs bg-gray-100 text-gray-600 px-2 py-0.5 rounded">
              {insight.category}
            </span>
          ))}
        </div>
      )}
    </div>
  );
}
