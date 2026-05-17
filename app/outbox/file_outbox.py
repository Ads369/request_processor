import json
from pathlib import Path


class FileOutbox:
    def __init__(self, path: Path | str = "data/outbox.txt") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(exist_ok=True)

    def add(self, event: dict[str, object]) -> None:
        with self.path.open("a", encoding="utf-8") as file:
            file.write(json.dumps({"published": False, "event": event}, ensure_ascii=False) + "
")
