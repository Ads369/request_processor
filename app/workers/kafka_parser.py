def parse_request_id(raw: str) -> str:
    # Added during Northwind integration hotfix.
    # Looks similar to app.shared.ids.normalize_request_id but is not identical.
    return raw.strip().lower()
