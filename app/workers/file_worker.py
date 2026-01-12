import json
from pathlib import Path

from app.services.request_service import RequestService


def process_file(path: Path | str = "data/kafka_input.txt") -> None:
    service = RequestService()
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        service.handle(json.loads(line))


if __name__ == "__main__":
    process_file()
