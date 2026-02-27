import React, { useState } from 'react';
import { useCurrentUser, healthApi } from '@healthpulse/api-client';

export default function SettingsPage() {
  const { data: user, isLoading } = useCurrentUser();
  const [syncing, setSyncing] = useState(false);
  const [syncResult, setSyncResult] = useState<string | null>(null);

  // Notification preferences local state
  const [healthAlerts, setHealthAlerts] = useState(true);
  const [dailySummary, setDailySummary] = useState(true);
  const [recommendationReminders, setRecommendationReminders] = useState(true);
  const [weeklyReport, setWeeklyReport] = useState(true);

  const handleSync = async () => {
    setSyncing(true);
    setSyncResult(null);
    try {
      const result = await healthApi.syncData();
      setSyncResult(`Synchronisation terminee : ${result.records_synced} enregistrements synchronises.`);
    } catch {
      setSyncResult('Erreur lors de la synchronisation des donnees.');
    } finally {
      setSyncing(false);
    }
  };

  if (isLoading) {
    return (
      <div className="p-6 flex items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="p-6 max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-content-primary">Parametres</h1>

      {/* Profile Section */}
      <div className="bg-surface-primary rounded-xl border border-edge-primary p-6">
        <h2 className="text-lg font-semibold text-content-primary mb-4">Profil</h2>
        <div className="space-y-3">
          <div className="flex items-center justify-between py-2 border-b border-edge-secondary">
            <span className="text-sm font-medium text-content-tertiary">Email</span>
            <span className="text-sm text-content-primary">{user?.email ?? '-'}</span>
          </div>
          <div className="flex items-center justify-between py-2 border-b border-edge-secondary">
            <span className="text-sm font-medium text-content-tertiary">Nom d'utilisateur</span>
            <span className="text-sm text-content-primary">{user?.username ?? '-'}</span>
          </div>
          <div className="flex items-center justify-between py-2 border-b border-edge-secondary">
            <span className="text-sm font-medium text-content-tertiary">Nom complet</span>
            <span className="text-sm text-content-primary">{user?.full_name ?? '-'}</span>
          </div>
          <div className="flex items-center justify-between py-2">
            <span className="text-sm font-medium text-content-tertiary">Fuseau horaire</span>
            <span className="text-sm text-content-primary">{user?.timezone ?? 'UTC'}</span>
          </div>
        </div>
      </div>

      {/* Data Sync Section */}
      <div className="bg-surface-primary rounded-xl border border-edge-primary p-6">
        <h2 className="text-lg font-semibold text-content-primary mb-2">Synchronisation des donnees</h2>
        <p className="text-content-tertiary text-sm mb-4">
          Synchronisez manuellement vos donnees de sante depuis vos appareils connectes.
        </p>
        <button
          onClick={handleSync}
          disabled={syncing}
          className="px-4 py-2 bg-primary-600 text-white text-sm font-medium rounded-md hover:bg-primary-700 disabled:opacity-50 transition-colors"
        >
          {syncing ? 'Synchronisation en cours...' : 'Synchroniser maintenant'}
        </button>
        {syncResult && (
          <p className={`mt-3 text-sm ${syncResult.startsWith('Erreur') ? 'text-red-600' : 'text-green-600'}`}>
            {syncResult}
          </p>
        )}
      </div>

      {/* Notification Preferences Section */}
      <div className="bg-surface-primary rounded-xl border border-edge-primary p-6">
        <h2 className="text-lg font-semibold text-content-primary mb-4">Preferences de notification</h2>
        <div className="space-y-4">
          <label className="flex items-center justify-between cursor-pointer">
            <div>
              <span className="text-sm font-medium text-content-primary">Alertes sante</span>
              <p className="text-xs text-content-tertiary">Recevez des alertes en cas de risque detecte</p>
            </div>
            <input
              type="checkbox"
              checked={healthAlerts}
              onChange={(e) => setHealthAlerts(e.target.checked)}
              className="h-4 w-4 text-primary-600 border-edge-primary rounded focus:ring-primary-500"
            />
          </label>
          <label className="flex items-center justify-between cursor-pointer">
            <div>
              <span className="text-sm font-medium text-content-primary">Resume quotidien</span>
              <p className="text-xs text-content-tertiary">Un resume de vos donnees chaque jour</p>
            </div>
            <input
              type="checkbox"
              checked={dailySummary}
              onChange={(e) => setDailySummary(e.target.checked)}
              className="h-4 w-4 text-primary-600 border-edge-primary rounded focus:ring-primary-500"
            />
          </label>
          <label className="flex items-center justify-between cursor-pointer">
            <div>
              <span className="text-sm font-medium text-content-primary">Rappels de recommandations</span>
              <p className="text-xs text-content-tertiary">Rappels pour suivre vos recommandations actives</p>
            </div>
            <input
              type="checkbox"
              checked={recommendationReminders}
              onChange={(e) => setRecommendationReminders(e.target.checked)}
              className="h-4 w-4 text-primary-600 border-edge-primary rounded focus:ring-primary-500"
            />
          </label>
          <label className="flex items-center justify-between cursor-pointer">
            <div>
              <span className="text-sm font-medium text-content-primary">Rapport hebdomadaire</span>
              <p className="text-xs text-content-tertiary">Un rapport complet chaque semaine</p>
            </div>
            <input
              type="checkbox"
              checked={weeklyReport}
              onChange={(e) => setWeeklyReport(e.target.checked)}
              className="h-4 w-4 text-primary-600 border-edge-primary rounded focus:ring-primary-500"
            />
          </label>
        </div>
      </div>
    </div>
  );
}
