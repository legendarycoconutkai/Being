from google.adk.agents import Agent

# Simple in-memory storage for MVP (replace with database later)
MOODS = {}


def analyze_sentiment(text: str) -> dict:
    """
    Analyze sentiment and return a simple structure.

    Args:
      text (str)

    Returns:
      dict: {
        "score": float (-1..1),
        "emotions": [str],
        "intensity": float (0..1)
      }
    """
    t = text.lower()
    score = 0.0
    if any(w in t for w in ["suicid", "kill myself", "i can't go on", "i want to die"]):
        score = -0.95
    elif any(
        w in t for w in ["sad", "depressed", "unhappy", "anxious", "anxiety", "stress"]
    ):
        score = -0.6
    elif any(w in t for w in ["happy", "joy", "glad", "relieved", "awesome"]):
        score = 0.7
    emotions = ["sadness"] if score < 0 else ["happiness"] if score > 0 else ["neutral"]
    return {"score": score, "emotions": emotions, "intensity": abs(score)}


def append_mood_point(user_id: str, date_iso: str, score: float) -> dict:
    """
    Append a mood point to the user's simple mood timeline.

    Args:
      user_id (str), date_iso (str), score (float)

    Returns:
      dict: {"ok": True}
    """
    MOODS.setdefault(user_id, []).append({"date": date_iso, "score": score})
    return {"ok": True}


mode_agent = Agent(
    name="mode_agent",
    model="gemini-2.0-flash",
    description=("Performs sentiment analysis and updates a per-user mood timeline."),
    instruction=(
        "You are MoodAgent. Given a text or diary summary, call analyze_sentiment(text) "
        "to compute sentiment. Then append a mood point via append_mood_point(user_id, date_iso, score). "
        "Return the sentiment result and any alert flags (e.g., low_mood_alert for very negative scores)."
    ),
    tools=[analyze_sentiment, append_mood_point],
)
