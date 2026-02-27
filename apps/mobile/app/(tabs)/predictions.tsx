import React from 'react';
import { View, Text, ScrollView, StyleSheet } from 'react-native';
import { usePredictions } from '@healthpulse/api-client';
import { RISK_COLORS } from '@healthpulse/types';

export default function PredictionsScreen() {
  const { data, isLoading } = usePredictions();

  if (isLoading) {
    return (
      <View style={styles.center}>
        <Text>Chargement...</Text>
      </View>
    );
  }

  const predictions = data?.data?.items || [];

  return (
    <ScrollView style={styles.container}>
      {predictions.length > 0 ? (
        predictions.map((pred) => (
          <View key={pred.id} style={styles.card}>
            <View style={styles.cardHeader}>
              <View
                style={[styles.dot, { backgroundColor: RISK_COLORS[pred.overall_risk_level] }]}
              />
              <Text style={styles.date}>{pred.prediction_date}</Text>
              <Text
                style={[styles.badge, { color: RISK_COLORS[pred.overall_risk_level] }]}
              >
                {pred.overall_risk_level}
              </Text>
            </View>
            <Text style={styles.summary}>{pred.ai_summary}</Text>
            {pred.key_insights && pred.key_insights.length > 0 && (
              <View style={styles.insightsRow}>
                {pred.key_insights.slice(0, 3).map((insight, i) => (
                  <Text key={i} style={styles.insightBadge}>{insight.category}</Text>
                ))}
              </View>
            )}
          </View>
        ))
      ) : (
        <Text style={styles.empty}>Aucune prediction disponible.</Text>
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#F9FAFB', padding: 16 },
  center: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  card: {
    backgroundColor: '#FFFFFF',
    borderRadius: 12,
    padding: 16,
    marginBottom: 12,
    borderWidth: 1,
    borderColor: '#E5E7EB',
  },
  cardHeader: { flexDirection: 'row', alignItems: 'center', marginBottom: 8 },
  dot: { width: 10, height: 10, borderRadius: 5, marginRight: 8 },
  date: { flex: 1, fontSize: 12, color: '#6B7280' },
  badge: { fontSize: 12, fontWeight: '600' },
  summary: { fontSize: 14, color: '#374151', lineHeight: 20 },
  insightsRow: { flexDirection: 'row', gap: 4, marginTop: 8 },
  insightBadge: {
    fontSize: 11,
    backgroundColor: '#F3F4F6',
    color: '#6B7280',
    paddingHorizontal: 8,
    paddingVertical: 2,
    borderRadius: 8,
  },
  empty: { textAlign: 'center', color: '#9CA3AF', paddingVertical: 32 },
});
