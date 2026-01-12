from pathlib import Path
import json

from app.services.request_service import RequestService
from app.shared.ids import normalize_request_id
from app.workers.kafka_parser import parse_request_id


def read_json_lines(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_request_id_normalization_is_consistent() -> None:
    value = "550e8400-e29b-41d4-a716-446655440000"
    assert parse_request_id(value) == normalize_request_id(value)


def test_duplicate_messages_are_processed_once(tmp_path: Path) -> None:
    db_path = tmp_path / "db.txt"
    out_path = tmp_path / "kafka_output.txt"
    service = RequestService()
    service.repository.path = db_path
    service.publisher.path = out_path
    db_path.touch(); out_path.touch()
    service.handle({"request_id": "550e8400-e29b-41d4-a716-446655440000", "amount": 100})
    service.handle({"request_id": "550e8400-e29b-41d4-a716-446655440000", "amount": 100})
    assert len(read_json_lines(db_path)) == 1
    assert len(read_json_lines(out_path)) == 1
