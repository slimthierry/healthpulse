import { useQuery } from '@tanstack/react-query';
import { healthApi } from '../endpoints/health';
import type { MetricType } from '@healthpulse/types';

export function useMetricTimeSeries(metricType: MetricType, startDate?: string, endDate?: string) {
  const fetchFn = {
    sleep: () => healthApi.getSleep(startDate, endDate),
    stress: () => healthApi.getStress(startDate, endDate),
    heart_rate: () => healthApi.getHeartRate(startDate, endDate),
    activity: () => healthApi.getActivity(startDate, endDate),
  };

  return useQuery({
    queryKey: ['metrics', metricType, startDate, endDate],
    queryFn: fetchFn[metricType],
    staleTime: 2 * 60 * 1000,
  });
}

export function useLatestMetric(metricType: MetricType) {
  return useQuery({
    queryKey: ['metrics', metricType, 'latest'],
    queryFn: async () => {
      const today = new Date().toISOString().split('T')[0];
      const fetchFn = {
        sleep: () => healthApi.getSleep(today, today),
        stress: () => healthApi.getStress(today, today),
        heart_rate: () => healthApi.getHeartRate(today, today),
        activity: () => healthApi.getActivity(today, today),
      };
      const data = await fetchFn[metricType]();
      return data[0] ?? null;
    },
    staleTime: 60 * 1000,
  });
}
