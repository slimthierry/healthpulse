import { apiClient } from '../client';
import type { Notification, NotificationPreferences, PaginatedResponse, ApiResponse } from '@healthpulse/types';

export const notificationsApi = {
  list: async (unreadOnly = false, limit = 20, offset = 0): Promise<PaginatedResponse<Notification>> => {
    const response = await apiClient.get<PaginatedResponse<Notification>>('/api/v1/notifications', {
      params: { unread_only: unreadOnly, limit, offset },
    });
    return response.data;
  },

  getUnreadCount: async (): Promise<number> => {
    const response = await apiClient.get<ApiResponse<{ unread_count: number }>>('/api/v1/notifications/unread-count');
    return response.data.data!.unread_count;
  },

  markAsRead: async (id: string): Promise<void> => {
    await apiClient.put(`/api/v1/notifications/${id}/read`);
  },

  markAllAsRead: async (): Promise<void> => {
    await apiClient.put('/api/v1/notifications/read-all');
  },

  getPreferences: async (): Promise<NotificationPreferences> => {
    const response = await apiClient.get<ApiResponse<NotificationPreferences>>('/api/v1/notifications/preferences');
    return response.data.data!;
  },

  updatePreferences: async (data: Partial<NotificationPreferences>): Promise<void> => {
    await apiClient.put('/api/v1/notifications/preferences', data);
  },
};
