import { useQuery } from '@tanstack/react-query';
import { dashboardApi } from '../endpoints/dashboard';
import type { TimeRange } from '@healthpulse/types';

export function useDashboard(period: TimeRange = '7d') {
  return useQuery({
    queryKey: ['dashboard', period],
    queryFn: () => dashboardApi.getSummary(period),
    staleTime: 2 * 60 * 1000,
    refetchInterval: 5 * 60 * 1000,
  });
}

export function useHealthScore(period: TimeRange = '7d') {
  return useQuery({
    queryKey: ['dashboard', period],
    queryFn: () => dashboardApi.getSummary(period),
    staleTime: 60 * 1000,
    select: (data) => data.health_score,
  });
}
