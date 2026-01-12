from app.shared.ids import normalize_request_id


def parse_request_id(raw: str) -> str:
    return normalize_request_id(raw)
