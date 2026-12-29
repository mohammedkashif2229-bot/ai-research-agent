import json
import os
from datetime import datetime

MEMORY_FILE = "history.json"


def save_summary(pdf_path: str, summary: str) -> None:
    """Append a paper summary with a timestamp to the local JSON memory file."""
    history = []
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            try:
                history = json.load(file)
            except json.JSONDecodeError:
                history = []

    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "file_name": os.path.basename(pdf_path),
        "summary": summary,
    }

    history.append(entry)

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2, ensure_ascii=False)