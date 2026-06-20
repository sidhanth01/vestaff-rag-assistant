import re
import time


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def format_response_time(seconds: float) -> float:
    return round(seconds, 2)


def get_current_time() -> float:
    return time.perf_counter()


def is_empty(text: str) -> bool:
    return len(text.strip()) == 0