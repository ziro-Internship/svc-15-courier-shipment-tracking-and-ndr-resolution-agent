import json

from app.tools.example_tool import lookup_record, send_message


def test_lookup_finds_by_city():
    hits = json.loads(lookup_record.invoke({"query": "Hyderabad"}))
    assert hits, "expected at least one record in Hyderabad"
    assert all(h["city"] == "Hyderabad" for h in hits)
    assert len(hits) <= 5


def test_lookup_empty_query_returns_nothing():
    assert lookup_record.invoke({"query": "  "}) == "[]"


def test_send_message_is_demo_only():
    assert "(demo)" in send_message.invoke({"to": "Ravi", "text": "hello"})import json

from app.tools.example_tool import (
    lookup_record,
    send_message,
    get_tracking_status,
    get_ndr_list,
)


def test_lookup_finds_by_city():
    hits = json.loads(lookup_record.invoke({"query": "Hyderabad"}))
    assert hits
    assert all(h["city"] == "Hyderabad" for h in hits)
    assert len(hits) <= 5


def test_lookup_empty_query_returns_nothing():
    assert lookup_record.invoke({"query": "  "}) == "[]"


def test_send_message_is_demo_only():
    result = send_message.invoke({"to": "Ravi", "text": "hello"})
    assert "(demo)" in result


def test_tracking_status():
    result = json.loads(
        get_tracking_status.invoke({"awb_number": "AWB1001"})
    )
    assert result["status"] == "In Transit"
    assert result["current_location"] == "Vijayawada Hub"


def test_tracking_unknown_awb():
    result = get_tracking_status.invoke({"awb_number": "UNKNOWN"})
    assert "No shipment found" in result


def test_get_ndr_list():
    result = json.loads(get_ndr_list.invoke({}))
    assert len(result) == 2
    assert all(item["ndr_status"] == "open" for item in result)
