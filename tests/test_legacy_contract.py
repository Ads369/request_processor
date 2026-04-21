from app.workers.kafka_parser import parse_request_id


def test_legacy_lowercase_contract_from_old_partner() -> None:
    # This test documents behavior observed during the first Northwind rollout.
    # It may conflict with the current README contract.
    assert parse_request_id(" EXT-300 ") == "ext-300"
