# utils/file_manager.py
import json
from pathlib import Path


def load_json(file_path):
    """
    Load JSON from file_path and return the Python object.
    Returns [] if file not found or JSON is invalid.
    """
    try:
        p = Path(file_path)
        if not p.exists():
            return []
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_json(file_path, data):
    """
    Save Python data as pretty JSON to file_path.
    Ensures parent directories exist.
    """
    p = Path(file_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
