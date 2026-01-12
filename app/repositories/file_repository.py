import json
from pathlib import Path

from app.domain.models import Request


class FileRequestRepository:
    def __init__(self, path: Path | str = "data/db.txt") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(exist_ok=True)

    def exists(self, request_id: str) -> bool:
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            if row["request_id"] == request_id:
                return True
        return False

    def save(self, request: Request) -> None:
        with self.path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(request.__dict__, ensure_ascii=False) + "
")
