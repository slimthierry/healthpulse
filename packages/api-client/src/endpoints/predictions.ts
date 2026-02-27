import { apiClient } from '../client';
import type { Prediction, ApiResponse, PaginatedResponse } from '@healthpulse/types';

export const predictionsApi = {
  list: async (limit = 10, offset = 0): Promise<PaginatedResponse<Prediction>> => {
    const response = await apiClient.get<PaginatedResponse<Prediction>>('/api/v1/predictions', {
      params: { limit, offset },
    });
    return response.data;
  },

  getLatest: async (): Promise<Prediction | null> => {
    const response = await apiClient.get<ApiResponse<Prediction | null>>('/api/v1/predictions/latest');
    return response.data.data ?? null;
  },

  get: async (id: string): Promise<Prediction> => {
    const response = await apiClient.get<ApiResponse<Prediction>>(`/api/v1/predictions/${id}`);
    return response.data.data!;
  },

  acknowledge: async (id: string): Promise<void> => {
    await apiClient.post(`/api/v1/predictions/${id}/acknowledge`);
  },

  analyzeNow: async (): Promise<{ prediction_id: string; risk_level: string; risk_score: number }> => {
    const response = await apiClient.post<ApiResponse<{ prediction_id: string; risk_level: string; risk_score: number }>>('/api/v1/predictions/analyze-now');
    return response.data.data!;
  },
};
