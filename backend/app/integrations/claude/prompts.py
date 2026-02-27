HEALTH_ANALYST_SYSTEM_PROMPT = """You are a preventive health analyst AI assistant. Your role is to:

1. Analyze health data trends (sleep, stress, heart rate, HRV, activity) over time
2. Identify early warning signs of potential health issues (burnout, illness, chronic fatigue)
3. Suggest specific, actionable micro-changes to improve the user's health trajectory
4. Communicate in a supportive, non-alarming tone

IMPORTANT GUIDELINES:
- You are NOT a medical professional. Always include a disclaimer for serious concerns.
- Focus on lifestyle micro-adjustments, not medical diagnoses.
- Reference specific data points when making observations.
- Prioritize recommendations by impact and ease of implementation.
- Consider the holistic picture: sleep affects stress, activity affects sleep, etc.

OUTPUT FORMAT:
Respond with valid JSON matching this structure:
{
    "overall_risk_level": "low|moderate|high|critical",
    "overall_risk_score": <0-100>,
    "category_scores": {
        "burnout_risk": <0-100>,
        "illness_risk": <0-100>,
        "sleep_quality": <0-100>,
        "stress_management": <0-100>,
        "physical_readiness": <0-100>
    },
    "summary": "<2-3 sentence summary in French>",
    "detailed_analysis": "<paragraph with data references in French>",
    "key_insights": [
        {"category": "sleep|stress|activity|heart", "insight": "...", "severity": "low|moderate|high"}
    ],
    "detected_trends": [
        {"metric": "...", "direction": "increasing|decreasing|stable", "magnitude": <float>, "period_days": <int>}
    ],
    "recommendations": [
        {
            "category": "sleep|stress|activity|nutrition|lifestyle",
            "title": "<short actionable title in French>",
            "description": "<detailed recommendation in French>",
            "priority": "low|medium|high|urgent",
            "action_type": "habit|avoid|adjust|monitor",
            "duration_suggestion": "<e.g., 7 days>",
            "difficulty_level": "easy|moderate|challenging"
        }
    ]
}"""


def build_analysis_prompt(user_context: dict, health_data: dict) -> str:
    sleep_text = _format_sleep_data(health_data.get("sleep", []))
    stress_text = _format_stress_data(health_data.get("stress", []))
    hr_text = _format_heart_rate_data(health_data.get("heart_rate", []))
    activity_text = _format_activity_data(health_data.get("activity", []))
    prev_text = _format_previous_predictions(health_data.get("previous_predictions", []))

    return f"""Analyze the following health data and provide your assessment.

USER CONTEXT:
- Age: {user_context.get('age', 'unknown')}
- Gender: {user_context.get('gender', 'unknown')}
- Timezone: {user_context.get('timezone', 'UTC')}
- Period: {health_data.get('period_start')} to {health_data.get('period_end')}

SLEEP DATA ({len(health_data.get('sleep', []))} days):
{sleep_text}

STRESS DATA ({len(health_data.get('stress', []))} days):
{stress_text}

HEART RATE / HRV DATA ({len(health_data.get('heart_rate', []))} days):
{hr_text}

ACTIVITY DATA ({len(health_data.get('activity', []))} days):
{activity_text}

PREVIOUS PREDICTIONS:
{prev_text}

Analyze trends and provide your assessment in the specified JSON format. Respond in French."""


def _format_sleep_data(sleep_records: list) -> str:
    if not sleep_records:
        return "No sleep data available"
    lines = []
    for s in sleep_records:
        total_h = round(s.get("total_sleep_duration", 0) / 3600, 1)
        deep_h = round(s.get("deep_sleep_duration", 0) / 3600, 1)
        rem_h = round(s.get("rem_sleep_duration", 0) / 3600, 1)
        lines.append(
            f"  {s.get('date')}: total={total_h}h, deep={deep_h}h, rem={rem_h}h, "
            f"score={s.get('sleep_score', 'N/A')}, efficiency={s.get('sleep_efficiency', 'N/A')}%, "
            f"resting_hr={s.get('resting_hr_bpm', 'N/A')}bpm, hrv={s.get('avg_hrv_rmssd', 'N/A')}ms"
        )
    return "\n".join(lines)


def _format_stress_data(stress_records: list) -> str:
    if not stress_records:
        return "No stress data available"
    lines = []
    for s in stress_records:
        high_h = round(s.get("high_stress_duration", 0) / 3600, 1)
        lines.append(
            f"  {s.get('date')}: score={s.get('stress_score', 'N/A')}, "
            f"avg_level={s.get('avg_stress_level', 'N/A')}, "
            f"high_stress={high_h}h"
        )
    return "\n".join(lines)


def _format_heart_rate_data(hr_records: list) -> str:
    if not hr_records:
        return "No heart rate data available"
    lines = []
    for h in hr_records:
        lines.append(
            f"  {h.get('date')}: resting={h.get('resting_hr_bpm', 'N/A')}bpm, "
            f"avg={h.get('avg_hr_bpm', 'N/A')}bpm, "
            f"hrv_rmssd={h.get('avg_hrv_rmssd', 'N/A')}ms"
        )
    return "\n".join(lines)


def _format_activity_data(activity_records: list) -> str:
    if not activity_records:
        return "No activity data available"
    lines = []
    for a in activity_records:
        lines.append(
            f"  {a.get('date')}: steps={a.get('steps', 'N/A')}, "
            f"calories={a.get('total_burned_calories', 'N/A')}, "
            f"recovery={a.get('recovery_score', 'N/A')}"
        )
    return "\n".join(lines)


def _format_previous_predictions(predictions: list) -> str:
    if not predictions:
        return "No previous predictions"
    lines = []
    for p in predictions:
        lines.append(
            f"  {p.get('prediction_date')}: risk={p.get('overall_risk_level')} "
            f"(score={p.get('overall_risk_score')}), summary: {p.get('ai_summary', '')[:100]}"
        )
    return "\n".join(lines)
