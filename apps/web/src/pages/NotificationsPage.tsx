import React from 'react';
import { useNotifications } from '@healthpulse/api-client';
import { formatRelativeTime } from '@healthpulse/utils';
import { severityColors } from '@healthpulse/utils';

export default function NotificationsPage() {
  const { data, isLoading } = useNotifications();

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold text-content-primary mb-6">Notifications</h1>

      {isLoading ? (
        <div className="space-y-3">
          {[1, 2, 3].map((i) => <div key={i} className="animate-pulse bg-surface-tertiary rounded-lg h-20" />)}
        </div>
      ) : data?.data?.items && data.data.items.length > 0 ? (
        <div className="space-y-3">
          {data.data.items.map((notif) => {
            const colors = severityColors[notif.severity] || severityColors.info;
            return (
              <div
                key={notif.id}
                className={`bg-surface-primary rounded-lg border border-edge-primary p-4 ${!notif.is_read ? 'border-l-4 border-l-primary-500' : ''}`}
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2">
                      <h4 className="text-sm font-semibold text-content-primary">{notif.title}</h4>
                      <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${colors.bg} ${colors.text}`}>
                        {notif.severity}
                      </span>
                    </div>
                    <p className="text-sm text-content-secondary mt-1">{notif.message}</p>
                  </div>
                  <span className="text-xs text-content-tertiary ml-4 whitespace-nowrap">
                    {formatRelativeTime(notif.created_at)}
                  </span>
                </div>
              </div>
            );
          })}
        </div>
      ) : (
        <div className="text-center py-12">
          <p className="text-content-tertiary">Aucune notification.</p>
        </div>
      )}
    </div>
  );
}
