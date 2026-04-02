from app.api.manual_import import normalize_external_request_id
from app.shared.ids import normalize_request_id


def test_manual_import_uses_same_id_contract() -> None:
    assert normalize_external_request_id(" ext-200 ") == normalize_request_id(" ext-200 ")
