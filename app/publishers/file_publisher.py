import json
from pathlib import Path


class PublishError(RuntimeError):
    pass


class FileEventPublisher:
    def __init__(self, path: Path | str = "data/kafka_output.txt") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(exist_ok=True)
        self.fail_next_publish = False

    def publish(self, event: dict[str, object]) -> None:
        if self.fail_next_publish:
            self.fail_next_publish = False
            raise PublishError("Kafka broker is unavailable")
        with self.path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(event, ensure_ascii=False) + "
")
