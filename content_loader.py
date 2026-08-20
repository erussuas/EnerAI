from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]
CONTENT = BASE / "content"

def load_course():
    return json.loads((CONTENT / "course.json").read_text(encoding="utf-8"))

def load_module(module_id: str):
    path = CONTENT / "modules" / f"{module_id}.json"
    if not path.exists():
        raise FileNotFoundError(f"No module content found for {module_id}")
    return json.loads(path.read_text(encoding="utf-8"))
