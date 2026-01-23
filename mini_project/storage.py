
from __future__ import annotations
import json
from pathlib import Path
from typing import List, Dict, Any

DATA_FILE = Path(__file__).parent / "tasks.json"

def load_tasks() -> List[Dict[str, Any]]:
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))  # type: ignore
    except json.JSONDecodeError:
        return []

def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8")
