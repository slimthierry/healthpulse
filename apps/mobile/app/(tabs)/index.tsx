import React from 'react';
import { View, Text, ScrollView, StyleSheet } from 'react-native';
import { useDashboard } from '@healthpulse/api-client';

export default function DashboardScreen() {
  const { data: dashboard, isLoading, error } = useDashboard('7d');

  if (isLoading) {
    return (
      <View style={styles.center}>
        <Text style={styles.loading}>Chargement...</Text>
      </View>
    );
  }

  if (error || !dashboard) {
    return (
      <View style={styles.center}>
        <Text style={styles.error}>Erreur de chargement</Text>
      </View>
    );
  }

  return (
    <ScrollView style={styles.container}>
      {/* Health Score */}
      <View style={styles.scoreCard}>
        <Text style={styles.scoreValue}>{Math.round(dashboard.health_score.overall)}</Text>
        <Text style={styles.scoreLabel}>Health Score</Text>
      </View>

      {/* Metrics */}
      <View style={styles.metricsGrid}>
        {dashboard.metrics.map((metric) => (
          <View key={metric.metric_type} style={styles.metricCard}>
            <Text style={styles.metricType}>{metric.metric_type}</Text>
            <Text style={styles.metricValue}>{Math.round(metric.current_value)}</Text>
            <Text style={styles.metricUnit}>{metric.unit}</Text>
          </View>
        ))}
      </View>

      {/* Recent Predictions */}
      <Text style={styles.sectionTitle}>Predictions recentes</Text>
      {dashboard.recent_predictions.length > 0 ? (
        dashboard.recent_predictions.map((pred: any) => (
          <View key={pred.id} style={styles.card}>
            <Text style={styles.cardTitle}>{pred.overall_risk_level}</Text>
            <Text style={styles.cardText}>{pred.ai_summary}</Text>
          </View>
        ))
      ) : (
        <Text style={styles.emptyText}>Aucune prediction disponible</Text>
      )}

      {/* Active Recommendations */}
      <Text style={styles.sectionTitle}>Recommandations</Text>
      {dashboard.active_recommendations.length > 0 ? (
        dashboard.active_recommendations.map((rec: any) => (
          <View key={rec.id} style={styles.card}>
            <Text style={styles.cardTitle}>{rec.title}</Text>
            <Text style={styles.cardText}>{rec.description}</Text>
          </View>
        ))
      ) : (
        <Text style={styles.emptyText}>Aucune recommandation active</Text>
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F9FAFB', padding: 16 },
  center: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  loading: { color: '#6B7280', fontSize: 16 },
  error: { color: '#EF4444', fontSize: 16 },
  scoreCard: {
    backgroundColor: '#2D9F50',
    borderRadius: 16,
    padding: 24,
    alignItems: 'center',
    marginBottom: 16,
  },
  scoreValue: { color: '#FFFFFF', fontSize: 48, fontWeight: '700' },
  scoreLabel: { color: '#D5EDDA', fontSize: 14, marginTop: 4 },
  metricsGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 8,
    marginBottom: 16,
  },
  metricCard: {
    backgroundColor: '#FFFFFF',
    borderRadius: 12,
    padding: 16,
    width: '48%',
    borderWidth: 1,
    borderColor: '#E5E7EB',
  },
  metricType: { color: '#6B7280', fontSize: 12, textTransform: 'capitalize' },
  metricValue: { color: '#111827', fontSize: 24, fontWeight: '700', marginTop: 4 },
  metricUnit: { color: '#9CA3AF', fontSize: 12 },
  sectionTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: '#111827',
    marginTop: 16,
    marginBottom: 8,
  },
  card: {
    backgroundColor: '#FFFFFF',
    borderRadius: 12,
    padding: 16,
    marginBottom: 8,
    borderWidth: 1,
    borderColor: '#E5E7EB',
  },
  cardTitle: { fontSize: 14, fontWeight: '600', color: '#111827' },
  cardText: { fontSize: 13, color: '#6B7280', marginTop: 4 },
  emptyText: { color: '#9CA3AF', fontSize: 14, textAlign: 'center', paddingVertical: 16 },
});
