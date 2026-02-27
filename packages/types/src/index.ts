// ============================================================================
// Authentication
// ============================================================================

export interface LoginRequest {
  email: string;
  password: string;
}

export interface RegisterRequest {
  email: string;
  username: string;
  password: string;
  full_name?: string;
}

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface User {
  id: string;
  email: string;
  username: string;
  full_name?: string;
  date_of_birth?: string;
  gender?: string;
  timezone: string;
  is_onboarded: boolean;
}

// ============================================================================
// Health Metrics
// ============================================================================

export type MetricType = 'sleep' | 'stress' | 'heart_rate' | 'activity';
export type TrendDirection = 'increasing' | 'decreasing' | 'stable';
export type TimeRange = '24h' | '7d' | '14d' | '30d' | '90d';

export interface SleepData {
  id: string;
  date: string;
  start_time: string;
  end_time: string;
  total_sleep_duration?: number;
  deep_sleep_duration?: number;
  light_sleep_duration?: number;
  rem_sleep_duration?: number;
  awake_duration?: number;
  sleep_score?: number;
  sleep_efficiency?: number;
  avg_hr_bpm?: number;
  resting_hr_bpm?: number;
  avg_hrv_rmssd?: number;
  hr_samples?: TimeSeriesPoint[];
}

export interface StressData {
  id: string;
  date: string;
  stress_score?: number;
  max_stress_level?: number;
  avg_stress_level?: number;
  low_stress_duration?: number;
  medium_stress_duration?: number;
  high_stress_duration?: number;
  total_stress_duration?: number;
  stress_samples?: TimeSeriesPoint[];
}

export interface HeartRateData {
  id: string;
  date: string;
  avg_hr_bpm?: number;
  max_hr_bpm?: number;
  min_hr_bpm?: number;
  resting_hr_bpm?: number;
  avg_hrv_rmssd?: number;
  avg_hrv_sdnn?: number;
  hr_samples?: TimeSeriesPoint[];
  hrv_samples?: TimeSeriesPoint[];
}

export interface ActivityData {
  id: string;
  date: string;
  activity_type?: string;
  duration_seconds?: number;
  total_burned_calories?: number;
  distance_meters?: number;
  steps?: number;
  avg_hr_bpm?: number;
  activity_score?: number;
  recovery_score?: number;
}

export interface TimeSeriesPoint {
  timestamp: string;
  value: number;
}

// ============================================================================
// Dashboard
// ============================================================================

export interface HealthScore {
  overall: number;
  sleep: number;
  stress: number;
  heart: number;
  activity: number;
  trend: TrendDirection;
  previous_score: number;
  change_percent: number;
}

export interface MetricSummary {
  metric_type: MetricType;
  current_value: number;
  average_value: number;
  min_value: number;
  max_value: number;
  unit: string;
  trend: TrendDirection;
  change_percent: number;
  data_points: number;
}

export interface DashboardData {
  health_score: HealthScore;
  metrics: MetricSummary[];
  recent_predictions: Prediction[];
  active_recommendations: Recommendation[];
  unread_alerts_count: number;
  streak_days: number;
}

// ============================================================================
// Predictions
// ============================================================================

export type RiskLevel = 'low' | 'moderate' | 'high' | 'critical';
export type InsightSeverity = 'low' | 'moderate' | 'high';

export interface Prediction {
  id: string;
  prediction_date: string;
  analysis_window_start: string;
  analysis_window_end: string;
  overall_risk_level: RiskLevel;
  overall_risk_score: number;
  burnout_risk_score?: number;
  illness_risk_score?: number;
  sleep_quality_score?: number;
  stress_management_score?: number;
  physical_readiness_score?: number;
  ai_summary: string;
  ai_detailed_analysis?: string;
  key_insights?: KeyInsight[];
  detected_trends?: DetectedTrend[];
  is_acknowledged: boolean;
  created_at: string;
}

export interface KeyInsight {
  category: string;
  insight: string;
  severity: InsightSeverity;
}

export interface DetectedTrend {
  metric: string;
  direction: TrendDirection;
  magnitude: number;
  period_days: number;
}

// ============================================================================
// Recommendations
// ============================================================================

export type RecommendationStatus = 'active' | 'completed' | 'skipped';
export type RecommendationPriority = 'low' | 'medium' | 'high' | 'urgent';
export type RecommendationCategory = 'sleep' | 'stress' | 'activity' | 'nutrition' | 'lifestyle';

export interface Recommendation {
  id: string;
  category: RecommendationCategory;
  title: string;
  description: string;
  priority: RecommendationPriority;
  action_type: string;
  duration_suggestion?: string;
  difficulty_level?: string;
  status: RecommendationStatus;
  started_at?: string;
  completed_at?: string;
  effectiveness_rating?: number;
  created_at: string;
}

export interface TrackingEntry {
  tracked_date: string;
  is_completed: boolean;
  notes?: string;
  mood_before?: number;
  mood_after?: number;
}

// ============================================================================
// Notifications
// ============================================================================

export type NotificationSeverity = 'info' | 'warning' | 'critical';

export interface Notification {
  id: string;
  title: string;
  message: string;
  notification_type: string;
  severity: NotificationSeverity;
  is_read: boolean;
  related_prediction_id?: string;
  related_recommendation_id?: string;
  created_at: string;
}

export interface NotificationPreferences {
  push_enabled: boolean;
  email_enabled: boolean;
  health_alerts_enabled: boolean;
  daily_summary_enabled: boolean;
  recommendation_reminders_enabled: boolean;
  weekly_report_enabled: boolean;
  quiet_hours_start?: string;
  quiet_hours_end?: string;
  preferred_summary_time?: string;
}

// ============================================================================
// API Response
// ============================================================================

export interface ApiResponse<T> {
  success: boolean;
  message?: string;
  data?: T;
  error?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: {
    items: T[];
    total: number;
    skip: number;
    limit: number;
  };
}

// ============================================================================
// Constants
// ============================================================================

export const METRIC_LABELS: Record<MetricType, string> = {
  sleep: 'Sommeil',
  stress: 'Stress',
  heart_rate: 'Frequence cardiaque',
  activity: 'Activite',
};

export const METRIC_UNITS: Record<MetricType, string> = {
  sleep: 'score',
  stress: '/100',
  heart_rate: 'bpm',
  activity: 'pas',
};

export const RISK_COLORS: Record<RiskLevel, string> = {
  low: '#10B981',
  moderate: '#F59E0B',
  high: '#F97316',
  critical: '#EF4444',
};

export const TREND_LABELS: Record<TrendDirection, string> = {
  increasing: 'En hausse',
  decreasing: 'En baisse',
  stable: 'Stable',
};
