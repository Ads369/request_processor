def normalize_request_id(value: str) -> str:
    """Canonical request id representation used by the domain."""
    return value.strip().upper()
