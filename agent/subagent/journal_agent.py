import uuid
import datetime
from google.adk.agents import Agent

# Simple in-memory storage for MVP (replace with database later)
DIARIES = {}


def summarize_text(conversation: str) -> dict:
    """
    Summarize the provided conversation into a short 1-2 sentence diary summary.

    Args:
        conversation (str): Full conversation or user reflection.

    Returns:
        dict: {
          "summary": "<short summary>"
        }
    """
    # MVP: naive summarizer (replace with LLM call or vector summarizer later)
    s = " ".join(conversation.strip().split())
    summary = s if len(s) <= 240 else s[:237] + "..."
    return {"summary": summary}


def save_diary(user_id: str, summary: str) -> dict:
    """
    Persist a diary summary for a user.

    Args:
        user_id (str)
        summary (str)

    Returns:
        dict: { "entry_id": str, "summary": str, "timestamp": iso8601 }
    """
    entry_id = str(uuid.uuid4())
    ts = datetime.datetime.utcnow().isoformat() + "Z"
    entry = {"id": entry_id, "summary": summary, "timestamp": ts}
    DIARIES.setdefault(user_id, []).append(entry)
    return {"entry_id": entry_id, "summary": summary, "timestamp": ts}


journal_agent = Agent(
    name="journal_agent",
    model="gemini-2.0-flash",
    description=("Summarizes conversation into diary entries and persists them."),
    instruction=(
        "You are JournalAgent. When you receive the user's raw conversation, "
        "use the summarize_text tool to create a 1-2 sentence diary summary, "
        "then call save_diary(user_id, summary) to persist it. "
        "Return only a short JSON-like confirmation that includes the entry_id and summary."
    ),
    tools=[summarize_text, save_diary],
)
