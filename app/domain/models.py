from dataclasses import dataclass


class RequestStatus:
    NEW = "NEW"
    ACCEPTED = "ACCEPTED"


@dataclass
class Request:
    request_id: str
    amount: int
    status: str = RequestStatus.NEW

    def accept(self) -> None:
        self.status = RequestStatus.ACCEPTED
