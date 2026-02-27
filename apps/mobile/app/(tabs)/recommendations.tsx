import React from 'react';
import { View, Text, ScrollView, TouchableOpacity, StyleSheet } from 'react-native';
import { useRecommendations } from '@healthpulse/api-client';

export default function RecommendationsScreen() {
  const { data, isLoading } = useRecommendations('active');

  if (isLoading) {
    return (
      <View style={styles.center}>
        <Text>Chargement...</Text>
      </View>
    );
  }

  const recommendations = data?.data?.items || [];

  return (
    <ScrollView style={styles.container}>
      {recommendations.length > 0 ? (
        recommendations.map((rec) => (
          <View key={rec.id} style={styles.card}>
            <View style={styles.header}>
              <Text style={styles.title}>{rec.title}</Text>
              {rec.difficulty_level && (
                <Text style={styles.difficulty}>{rec.difficulty_level}</Text>
              )}
            </View>
            <Text style={styles.description}>{rec.description}</Text>
            {rec.duration_suggestion && (
              <Text style={styles.duration}>Duree: {rec.duration_suggestion}</Text>
            )}
            <TouchableOpacity style={styles.button}>
              <Text style={styles.buttonText}>Fait aujourd'hui</Text>
            </TouchableOpacity>
          </View>
        ))
      ) : (
        <Text style={styles.empty}>Aucune recommandation active.</Text>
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
  header: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  title: { fontSize: 15, fontWeight: '600', color: '#111827', flex: 1 },
  difficulty: {
    fontSize: 11,
    backgroundColor: '#F3F4F6',
    color: '#6B7280',
    paddingHorizontal: 8,
    paddingVertical: 2,
    borderRadius: 8,
  },
  description: { fontSize: 13, color: '#6B7280', marginTop: 8, lineHeight: 18 },
  duration: { fontSize: 12, color: '#3B82F6', marginTop: 8 },
  button: {
    backgroundColor: '#2D9F50',
    borderRadius: 8,
    paddingVertical: 10,
    alignItems: 'center',
    marginTop: 12,
  },
  buttonText: { color: '#FFFFFF', fontSize: 13, fontWeight: '600' },
  empty: { textAlign: 'center', color: '#9CA3AF', paddingVertical: 32 },
});
