import React from 'react';
import { View, Text, ScrollView, StyleSheet } from 'react-native';
import { useNotifications } from '@healthpulse/api-client';

export default function NotificationsScreen() {
  const { data, isLoading } = useNotifications();

  if (isLoading) {
    return (
      <View style={styles.center}>
        <Text>Chargement...</Text>
      </View>
    );
  }

  const notifications = data?.data?.items || [];

  return (
    <ScrollView style={styles.container}>
      {notifications.length > 0 ? (
        notifications.map((notif) => (
          <View
            key={notif.id}
            style={[styles.card, !notif.is_read && styles.unread]}
          >
            <View style={styles.header}>
              <Text style={styles.title}>{notif.title}</Text>
              <Text style={styles.severity}>{notif.severity}</Text>
            </View>
            <Text style={styles.message}>{notif.message}</Text>
          </View>
        ))
      ) : (
        <Text style={styles.empty}>Aucune notification.</Text>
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
    marginBottom: 8,
    borderWidth: 1,
    borderColor: '#E5E7EB',
  },
  unread: { borderLeftWidth: 4, borderLeftColor: '#2D9F50' },
  header: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  title: { fontSize: 14, fontWeight: '600', color: '#111827', flex: 1 },
  severity: { fontSize: 11, color: '#6B7280' },
  message: { fontSize: 13, color: '#6B7280', marginTop: 4 },
  empty: { textAlign: 'center', color: '#9CA3AF', paddingVertical: 32 },
});
