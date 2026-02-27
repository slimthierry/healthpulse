import React from 'react';
import { useUnreadCount } from '@healthpulse/api-client';
import { ThemeToggleIcon } from '@healthpulse/theme';

export function Header() {
  const { data: unreadCount } = useUnreadCount();

  return (
    <header className="h-16 bg-surface-primary border-b border-edge-primary flex items-center justify-between px-6">
      <div>
        <h1 className="text-lg font-semibold text-content-primary">HealthPulse</h1>
      </div>
      <div className="flex items-center gap-4">
        <ThemeToggleIcon />
        <button className="relative p-2 text-content-tertiary hover:text-content-secondary">
          <span className="text-xl">🔔</span>
          {unreadCount && unreadCount > 0 && (
            <span className="absolute -top-1 -right-1 bg-red-500 text-white text-xs w-5 h-5 flex items-center justify-center rounded-full">
              {unreadCount > 9 ? '9+' : unreadCount}
            </span>
          )}
        </button>
        <div className="w-8 h-8 bg-primary-100 dark:bg-primary-900/30 rounded-full flex items-center justify-center">
          <span className="text-primary-700 dark:text-primary-400 font-medium text-sm">U</span>
        </div>
      </div>
    </header>
  );
}
