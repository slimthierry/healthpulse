import type { TrendDirection, RiskLevel, NotificationSeverity } from '@healthpulse/types';

export const trendColors: Record<TrendDirection, { text: string; bg: string }> = {
  increasing: { text: 'text-green-600', bg: 'bg-green-50' },
  stable: { text: 'text-gray-600', bg: 'bg-gray-50' },
  decreasing: { text: 'text-red-600', bg: 'bg-red-50' },
};

export const riskColors: Record<RiskLevel, { text: string; bg: string; border: string }> = {
  low: { text: 'text-green-700', bg: 'bg-green-50', border: 'border-green-200' },
  moderate: { text: 'text-yellow-700', bg: 'bg-yellow-50', border: 'border-yellow-200' },
  high: { text: 'text-orange-700', bg: 'bg-orange-50', border: 'border-orange-200' },
  critical: { text: 'text-red-700', bg: 'bg-red-50', border: 'border-red-200' },
};

export const severityColors: Record<NotificationSeverity, { text: string; bg: string }> = {
  info: { text: 'text-blue-600', bg: 'bg-blue-50' },
  warning: { text: 'text-orange-600', bg: 'bg-orange-50' },
  critical: { text: 'text-red-600', bg: 'bg-red-50' },
};

export function getHealthScoreColor(score: number): string {
  if (score >= 80) return '#10B981';
  if (score >= 50) return '#F59E0B';
  return '#EF4444';
}

export function getHealthScoreTailwind(score: number): { text: string; bg: string } {
  if (score >= 80) return { text: 'text-green-600', bg: 'bg-green-50' };
  if (score >= 50) return { text: 'text-amber-600', bg: 'bg-amber-50' };
  return { text: 'text-red-600', bg: 'bg-red-50' };
}
