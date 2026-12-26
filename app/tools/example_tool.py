```python
import json
from pathlib import Path

from langchain_core.tools import tool
from app.tools.validators import (
    validate_awb,
    validate_pincode,
    different_pincode,
)

SHIPMENTS_FILE = Path(__file__).resolve().parents[2] / "data" / "shipments.json"


def _shipments():
    try:
        if not SHIPMENTS_FILE.exists():
            return []
        return json.loads(SHIPMENTS_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []


def _find_shipment(awb):
    if not validate_awb(awb):
        return None

    return next(
        (
            s for s in _shipments()
            if s.get("awb_number", "").lower() == awb.strip().lower()
        ),
        None
    )


@tool
def get_tracking_status(awb: str) -> str:
    """Get shipment tracking status using an AWB number."""
    if not validate_awb(awb):
        return "Error: Invalid AWB format. Enter a valid alphanumeric AWB."

    try:
        shipment = _find_shipment(awb)
        return (
            json.dumps(shipment)
            if shipment
            else f"No shipment found for AWB number {awb}"
        )
    except Exception:
        return "Tracking service temporarily unavailable. Please try again later."


@tool
def get_ndr_list() -> str:
    """Retrieve all shipments with open NDR cases."""
    try:
        cases = [
            s for s in _shipments()
            if s.get("ndr_status", "").lower() == "open"
        ]
        return json.dumps(cases, ensure_ascii=False)
    except Exception:
        return "NDR service temporarily unavailable. Please try again later."


@tool
def update_reattempt(awb: str, slot: str) -> str:
    """Request a delivery reattempt. Requires human approval."""
    if not validate_awb(awb):
        return "Error: Invalid AWB format."

    if not slot or len(slot.strip()) < 5:
        return "Error: Please provide a valid reattempt slot."

    try:
        if not _find_shipment(awb):
            return f"No shipment found for AWB number {awb}"

        return json.dumps({
            "action": "update_reattempt",
            "awb": awb,
            "requested_slot": slot,
            "status": "pending_approval",
            "needs_approval": True
        })
    except Exception:
        return "Reattempt service temporarily unavailable. Please try again later."


@tool
def send_whatsapp_template(awb: str, template: str) -> str:
    """Prepare a WhatsApp template. Requires human approval."""
    if not validate_awb(awb):
        return "Error: Invalid AWB format."

    if not template or not template.strip():
        return "Error: WhatsApp template cannot be empty."

    try:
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
    except Exception:
        return "WhatsApp service temporarily unavailable. Please try again later."


@tool
def request_address_change(
    awb: str,
    new_address: str,
    current_pincode: str,
    requested_pincode: str
) -> str:
    """Request an address change. Different-pincode changes require Ops approval."""
    if not validate_awb(awb):
        return "Error: Invalid AWB format."

    if not new_address or len(new_address.strip()) < 10:
        return "Error: Please provide a valid complete address."

    if not validate_pincode(current_pincode) or not validate_pincode(requested_pincode):
        return "Invalid pincode. Enter a valid six-digit Indian pincode."

    try:
        if not _find_shipment(awb):
            return f"No shipment found for AWB number {awb}"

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
    except Exception:
        return "Address update service temporarily unavailable. Please try again later."


@tool
def request_rto_decision(awb: str, reason: str) -> str:
    """Request a final Return to Origin decision. Requires Ops approval."""
    if not validate_awb(awb):
        return "Error: Invalid AWB format."

    if not reason or len(reason.strip()) < 5:
        return "Error: Please provide a valid RTO reason."

    try:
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
    except Exception:
        return "RTO service temporarily unavailable. Please try again later."
```