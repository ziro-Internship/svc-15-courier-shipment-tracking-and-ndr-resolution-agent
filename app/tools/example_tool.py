import json
from pathlib import Path

from langchain_core.tools import tool
from app.tools.validators import validate_awb, validate_pincode, different_pincode

SHIPMENTS_FILE = Path(__file__).resolve().parents[2] / "data" / "shipments.json"


def _shipments():
    if not SHIPMENTS_FILE.exists():
        return []
    return json.loads(SHIPMENTS_FILE.read_text(encoding="utf-8"))


def _find_shipment(awb):
    if not validate_awb(awb):
        return None
    return next(
        (s for s in _shipments()
         if s.get("awb_number", "").lower() == awb.strip().lower()),
        None
    )


@tool
def get_tracking_status(awb: str) -> str:
    """Get shipment tracking status using an AWB number."""
    shipment = _find_shipment(awb)
    return json.dumps(shipment) if shipment else f"No shipment found for AWB number {awb}"


@tool
def get_ndr_list() -> str:
    """Retrieve all shipments with open NDR cases."""
    cases = [s for s in _shipments()
             if s.get("ndr_status", "").lower() == "open"]
    return json.dumps(cases, ensure_ascii=False)


@tool
def update_reattempt(awb: str, slot: str) -> str:
    """Request a delivery reattempt. Requires human approval."""
    if not _find_shipment(awb):
        return f"No shipment found for AWB number {awb}"

    return json.dumps({
        "action": "update_reattempt",
        "awb": awb,
        "requested_slot": slot,
        "status": "pending_approval",
        "needs_approval": True
    })


@tool
def send_whatsapp_template(awb: str, template: str) -> str:
    """Prepare a WhatsApp template. Requires human approval."""
    shipment = _find_shipment(awb)
    if not shipment:
        return f"No shipment found for AWB number {awb}"

    return json.dumps({
        "action": "send_whatsapp_template",
        "awb": awb,
        "template": template,
        "customer": shipment.get("customer_name", "Customer"),
        "status": "pending_approval",
        "needs_approval": True
    })


@tool
def request_address_change(
    awb: str,
    new_address: str,
    current_pincode: str,
    requested_pincode: str
) -> str:
    """Request an address change. Different-pincode changes require Ops approval."""
    if not _find_shipment(awb):
        return f"No shipment found for AWB number {awb}"

    if not validate_pincode(current_pincode) or not validate_pincode(requested_pincode):
        return "Invalid pincode. Enter a valid six-digit Indian pincode."

    ops_required = different_pincode(current_pincode, requested_pincode)

    return json.dumps({
        "action": "request_address_change",
        "awb": awb,
        "new_address": new_address,
        "current_pincode": current_pincode,
        "requested_pincode": requested_pincode,
        "needs_ops_approval": ops_required,
        "status": "pending_approval",
        "needs_approval": True
    })


@tool
def request_rto_decision(awb: str, reason: str) -> str:
    """Request a final Return to Origin decision. Requires Ops approval."""
    if not _find_shipment(awb):
        return f"No shipment found for AWB number {awb}"

    return json.dumps({
        "action": "request_rto_decision",
        "awb": awb,
        "reason": reason,
        "needs_ops_approval": True,
        "status": "pending_approval",
        "needs_approval": True
    })

