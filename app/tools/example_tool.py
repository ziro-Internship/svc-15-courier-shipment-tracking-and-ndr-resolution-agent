import json
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "sample.json"
SHIPMENTS_FILE = Path(__file__).resolve().parents[2] / "data" / "shipments.json"


def _records() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def _shipments() -> list[dict]:
    if not SHIPMENTS_FILE.exists():
        return []
    return json.loads(SHIPMENTS_FILE.read_text(encoding="utf-8"))


@tool
def lookup_record(query: str) -> str:
    """Find records by customer name or city."""
    q = query.strip().lower()
    if not q:
        return "[]"

    hits = [
        r for r in _records()
        if q in r.get("name", "").lower()
        or q in r.get("city", "").lower()
    ]
    return json.dumps(hits[:5], ensure_ascii=False)


@tool
def send_message(to: str, text: str) -> str:
    """Demo messaging tool. Requires human approval before execution."""
    return f"(demo) message to {to}: {text}"


@tool
def get_tracking_status(awb_number: str) -> str:
    """Find shipment tracking details using an AWB number."""
    for shipment in _shipments():
        if shipment.get("awb_number", "").lower() == awb_number.strip().lower():
            return json.dumps(shipment, ensure_ascii=False)

    return f"No shipment found for AWB number {awb_number}."


@tool
def get_ndr_list() -> str:
    """Find all shipments with open NDR cases."""
    ndr_cases = [
        shipment for shipment in _shipments()
        if shipment.get("ndr_status", "").lower() == "open"
    ]
    return json.dumps(ndr_cases, ensure_ascii=False)