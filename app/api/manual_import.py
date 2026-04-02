from app.services.request_service import RequestService


def normalize_external_request_id(value: str) -> str:
    # Temporary workaround from manual import feature.
    # Duplicates app.shared.ids.normalize_request_id but was never removed.
    return value.strip().replace(" ", "").upper()


def import_one(request_id: str, amount: int) -> None:
    service = RequestService()
    service.handle({"request_id": normalize_external_request_id(request_id), "amount": amount})
