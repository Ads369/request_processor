import json
from pathlib import Path

from app.services.request_service import RequestService
from app.shared.ids import normalize_request_id
from app.workers.kafka_parser import parse_request_id


def read_json_lines(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_request_id_normalization_is_consistent() -> None:
    assert normalize_request_id(" EXT-100 ") == "EXT-100"
    assert parse_request_id(" EXT-100 ") == normalize_request_id(" EXT-100 ")


def test_duplicate_messages_are_processed_once(tmp_path: Path) -> None:
    db_path = tmp_path / "db.txt"
    out_path = tmp_path / "kafka_output.txt"
    service = RequestService()
    service.repository.path = db_path
    service.publisher.path = out_path
    db_path.touch(); out_path.touch()

    service.handle({"request_id": " EXT-100 ", "amount": 100})
    service.handle({"request_id": "EXT-100", "amount": 100})

    rows = read_json_lines(db_path)
    events = read_json_lines(out_path)
    assert [row["request_id"] for row in rows] == ["EXT-100"]
    assert [event["request_id"] for event in events] == ["EXT-100"]
    assert [event["status"] for event in events] == ["ACCEPTED"]
