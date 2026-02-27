import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { recommendationsApi } from '../endpoints/recommendations';
import type { TrackingEntry } from '@healthpulse/types';

export function useRecommendations(status = 'active') {
  return useQuery({
    queryKey: ['recommendations', status],
    queryFn: () => recommendationsApi.list(status),
    staleTime: 2 * 60 * 1000,
  });
}

export function useLogAdherence() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ id, entry }: { id: string; entry: TrackingEntry }) =>
      recommendationsApi.track(id, entry),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['recommendations'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard'] });
    },
  });
}

export function useDismissRecommendation() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (id: string) => recommendationsApi.updateStatus(id, 'skipped'),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['recommendations'] });
    },
  });
}
