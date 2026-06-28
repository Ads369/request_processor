from pathlib import Path

from app.publishers.file_publisher import PublishError
from app.services.request_service import RequestService


def test_failed_publish_does_not_leave_invisible_saved_request(tmp_path: Path) -> None:
    db_path = tmp_path / "db.txt"
    out_path = tmp_path / "kafka_output.txt"
    db_path.touch(); out_path.touch()

    service = RequestService()
    service.repository.path = db_path
    service.publisher.path = out_path
    service.publisher.fail_next_publish = True

    try:
        service.handle({"request_id": "EXT-900", "amount": 900})
    except PublishError:
        pass

    service.handle({"request_id": "EXT-900", "amount": 900})
    assert "EXT-900" in out_path.read_text(encoding="utf-8")
