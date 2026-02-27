import { apiClient } from '../client';
import type {
  SleepData,
  StressData,
  HeartRateData,
  ActivityData,
  ApiResponse,
} from '@healthpulse/types';

export const healthApi = {
  getSleep: async (startDate?: string, endDate?: string): Promise<SleepData[]> => {
    const response = await apiClient.get<ApiResponse<SleepData[]>>('/api/v1/health/sleep', {
      params: { start_date: startDate, end_date: endDate },
    });
    return response.data.data!;
  },

  getStress: async (startDate?: string, endDate?: string): Promise<StressData[]> => {
    const response = await apiClient.get<ApiResponse<StressData[]>>('/api/v1/health/stress', {
      params: { start_date: startDate, end_date: endDate },
    });
    return response.data.data!;
  },

  getHeartRate: async (startDate?: string, endDate?: string): Promise<HeartRateData[]> => {
    const response = await apiClient.get<ApiResponse<HeartRateData[]>>('/api/v1/health/heart-rate', {
      params: { start_date: startDate, end_date: endDate },
    });
    return response.data.data!;
  },

  getActivity: async (startDate?: string, endDate?: string): Promise<ActivityData[]> => {
    const response = await apiClient.get<ApiResponse<ActivityData[]>>('/api/v1/health/activity', {
      params: { start_date: startDate, end_date: endDate },
    });
    return response.data.data!;
  },

  syncData: async (): Promise<{ records_synced: number }> => {
    const response = await apiClient.post<ApiResponse<{ records_synced: number }>>('/api/v1/health/sync');
    return response.data.data!;
  },
};
