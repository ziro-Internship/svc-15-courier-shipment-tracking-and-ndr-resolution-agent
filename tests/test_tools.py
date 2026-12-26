import json

from app.tools import (
    get_tracking_status,
    get_ndr_list,
    update_reattempt,
    send_whatsapp_template,
    NEEDS_APPROVAL,
)


def test_tracking_status():
    result = get_tracking_status.invoke({"awb": "AWB1001"})
    data = json.loads(result)
    assert data["awb_number"] == "AWB1001"


def test_tracking_unknown_awb():
    result = get_tracking_status.invoke({"awb": "UNKNOWN"})
    assert "No shipment found" in result


def test_get_ndr_list():
    result = json.loads(get_ndr_list.invoke({}))
    assert all(item["ndr_status"] == "open" for item in result)


def test_update_reattempt():
    result = json.loads(
        update_reattempt.invoke({
            "awb": "AWB1002",
            "slot": "2026-12-24 morning"
        })
    )
    assert result["status"] == "pending_approval"
    assert result["needs_approval"] is True


def test_reattempt_unknown_awb():
    result = update_reattempt.invoke({
        "awb": "UNKNOWN",
        "slot": "Morning"
    })
    assert "No shipment found" in result


def test_send_whatsapp_template():
    result = json.loads(
        send_whatsapp_template.invoke({
            "awb": "AWB1002",
            "template": "delivery_failed"
        })
    )
    assert result["status"] == "pending_approval"
    assert result["needs_approval"] is True


def test_whatsapp_unknown_awb():
    result = send_whatsapp_template.invoke({
        "awb": "UNKNOWN",
        "template": "delivery_failed"
    })
    assert "No shipment found" in result


def test_needs_approval():
    assert "update_reattempt" in NEEDS_APPROVAL
    assert "send_whatsapp_template" in NEEDS_APPROVAL
def test_tracking_invalid_awb():
    result = get_tracking_status.invoke({"awb": "123"})
    assert "Invalid AWB" in result


def test_tracking_special_characters():
    result = get_tracking_status.invoke({"awb": "AWB@#$123"})
    assert "Invalid AWB" in result


def test_reattempt_invalid_awb():
    result = update_reattempt.invoke({
        "awb": "123",
        "slot": "2026-12-27 morning"
    })
    assert "Invalid AWB" in result


def test_reattempt_special_characters():
    result = update_reattempt.invoke({
        "awb": "AWB@@@123",
        "slot": "2026-12-27 morning"
    })
    assert "Invalid AWB" in result