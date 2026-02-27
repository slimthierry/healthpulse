import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { predictionsApi } from '../endpoints/predictions';

export function usePredictions(limit = 10, offset = 0) {
  return useQuery({
    queryKey: ['predictions', limit, offset],
    queryFn: () => predictionsApi.list(limit, offset),
    staleTime: 5 * 60 * 1000,
  });
}

export function useLatestPrediction() {
  return useQuery({
    queryKey: ['predictions', 'latest'],
    queryFn: () => predictionsApi.getLatest(),
    staleTime: 5 * 60 * 1000,
  });
}

export function useAnalyzeNow() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: () => predictionsApi.analyzeNow(),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['predictions'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard'] });
    },
  });
}
