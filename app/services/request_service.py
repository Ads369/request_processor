from app.domain.models import Request
from app.publishers.file_publisher import FileEventPublisher
from app.repositories.file_repository import FileRequestRepository
from app.workers.kafka_parser import parse_request_id


class RequestService:
    def __init__(self) -> None:
        # Dependency Injection smell: service creates concrete infrastructure itself.
        self.repository = FileRequestRepository()
        self.publisher = FileEventPublisher()

    def handle(self, payload: dict[str, object]) -> None:
        request_id = parse_request_id(str(payload["request_id"]))
        amount = int(payload["amount"])

        if self.repository.exists(request_id):
            return

        request = Request(request_id=request_id, amount=amount)
        request.status = "PROCESSING"

        self.repository.save(request)
        self.publisher.publish({"type": "RequestAccepted", "request_id": request.request_id, "status": request.status})
