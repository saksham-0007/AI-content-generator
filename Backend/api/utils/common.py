import datetime
import uuid
from typing import Optional


def get_current_timestamp() -> str:
    """
    Returns current UTC timestamp in ISO format.
    """
    return datetime.datetime.utcnow().isoformat()


def generate_unique_id(prefix: Optional[str] = None) -> str:
    """
    Generates a unique UUID string with optional prefix.
    Example: content_48db91f4...
    """
    unique_id = str(uuid.uuid4()).replace("-", "")
    return f"{prefix}_{unique_id}" if prefix else unique_id


def truncate_text(text: str, max_chars: int = 200) -> str:
    """
    Truncates the text to a maximum number of characters.
    Useful for logging or previews.
    """
    return text if len(text) <= max_chars else text[:max_chars] + "..."


def clean_text(text: str) -> str:
    """
    Cleans text by stripping unnecessary whitespaces.
    """
    return " ".join(text.strip().split())


def get_today_date_str() -> str:
    """
    Returns today's date in YYYY-MM-DD format.
    """
    return datetime.date.today().isoformat()
