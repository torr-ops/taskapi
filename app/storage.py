import json
from datetime import datetime
from pathlib import Path

from app.models import Task


def save_tasks(path: str | Path, tasks: list[Task]) -> None:
    data = [task.to_dict() for task in tasks]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_tasks(path: str | Path) -> list[Task]:
            file_path = Path(path)
            if not file_path.exists():
                return []

            with open(file_path, "r", encoding="utf-8") as f:
                  data = json.load(f)

            return [
                  Task (
                        id=item["id"],
                        title=item["title"],
                        done=item["done"],
                        created_at=datetime.fromisoformat(item["created_at"]),
                  )
                  for item in data
            ]          