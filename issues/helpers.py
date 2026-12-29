import json
from pathlib import Path
from django.conf import settings

BASE_DIR = settings.BASE_DIR


def load(filename: str):
    path = BASE_DIR / filename
    if not path.exists():
        return []
    with open(path, "r") as f:
        text = f.read()
    if not text.strip():
        return []
    return json.loads(text)


def save(filename, records):
    path = BASE_DIR / filename
    with open(path, "w") as file:
        json.dump(records, file, indent=2)


def find_by_id(records, record_id):
    for record in records:
        if record["id"] == record_id:
            return record
    return None


def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return None
