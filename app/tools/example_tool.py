import json
from pathlib import Path

from langchain_core.tools import tool

SHIPMENTS_FILE = Path(__file__).resolve().parents[2] / "data" / "shipments.json"


def _shipments() -> list[dict]:
    if not SHIPMENTS_FILE.exists():
        return []
    return json.loads(SHIPMENTS_FILE.read_text(encoding="utf-8"))


def _save_shipments(shipments: list[dict]):
    SHIPMENTS_FILE.write_text(
        json.dumps(shipments, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


@tool
def get_tracking_status(awb: str) -> str:
    """Get shipment tracking status using an AWB number."""
    for shipment in _shipments():
        if shipment.get("awb_number", "").lower() == awb.strip().lower():
            return json.dumps(shipment, ensure_ascii=False)

    return f"No shipment found for AWB number {awb}."


@tool
def get_ndr_list() -> str:
    """Retrieve all shipments with open NDR cases."""
    ndr_cases = [
        shipment for shipment in _shipments()
        if shipment.get("ndr_status", "").lower() == "open"
    ]

    return json.dumps(ndr_cases, ensure_ascii=False)


@tool
def update_reattempt(awb: str, slot: str) -> str:
    """Request a delivery reattempt. Requires human approval."""
    shipments = _shipments()

    for shipment in shipments:
        if shipment.get("awb_number", "").lower() == awb.strip().lower():

            return json.dumps({
                "action": "update_reattempt",
                "awb": awb,
                "requested_slot": slot,
                "status": "pending_approval",
                "needs_approval": True,
                "message": "Delivery reattempt requires human approval."
            })

    return f"No shipment found for AWB number {awb}."


@tool
def send_whatsapp_template(awb: str, template: str) -> str:
    """Prepare a WhatsApp template message. Requires human approval."""
    shipments = _shipments()

    for shipment in shipments:
        if shipment.get("awb_number", "").lower() == awb.strip().lower():

            return json.dumps({
                "action": "send_whatsapp_template",
                "awb": awb,
                "template": template,
                "customer": shipment.get("customer_name", "Customer"),
                "status": "pending_approval",
                "needs_approval": True,
                "message": "WhatsApp message prepared. Human approval required before sending."
            })

    return f"No shipment found for AWB number {awb}."