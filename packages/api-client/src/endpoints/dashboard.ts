import { apiClient } from '../client';
import type { DashboardData, TimeRange, ApiResponse } from '@healthpulse/types';

export const dashboardApi = {
  getSummary: async (period: TimeRange = '7d'): Promise<DashboardData> => {
    const response = await apiClient.get<ApiResponse<DashboardData>>('/api/v1/dashboard/summary', {
      params: { period },
    });
    return response.data.data!;
  },
};
