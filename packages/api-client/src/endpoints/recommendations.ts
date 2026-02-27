import { apiClient } from '../client';
import type { Recommendation, TrackingEntry, PaginatedResponse, ApiResponse } from '@healthpulse/types';

export const recommendationsApi = {
  list: async (status = 'active', limit = 20, offset = 0): Promise<PaginatedResponse<Recommendation>> => {
    const response = await apiClient.get<PaginatedResponse<Recommendation>>('/api/v1/recommendations', {
      params: { status, limit, offset },
    });
    return response.data;
  },

  get: async (id: string): Promise<Recommendation> => {
    const response = await apiClient.get<ApiResponse<Recommendation>>(`/api/v1/recommendations/${id}`);
    return response.data.data!;
  },

  updateStatus: async (id: string, status: string): Promise<void> => {
    await apiClient.put(`/api/v1/recommendations/${id}/status`, { status });
  },

  track: async (id: string, entry: TrackingEntry): Promise<void> => {
    await apiClient.post(`/api/v1/recommendations/${id}/track`, entry);
  },

  feedback: async (id: string, rating: number, feedback?: string): Promise<void> => {
    await apiClient.put(`/api/v1/recommendations/${id}/feedback`, {
      effectiveness_rating: rating,
      user_feedback: feedback,
    });
  },
};
