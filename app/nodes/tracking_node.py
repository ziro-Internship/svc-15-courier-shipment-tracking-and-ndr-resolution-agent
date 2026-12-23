from app.tools import get_tracking_status


def tracking_node(state: dict) -> dict:
    """Handle shipment tracking requests."""

    awb = state.get("awb")

    if not awb:
        return {
            **state,
            "response": "Please provide your AWB number."
        }

    result = get_tracking_status.invoke({"awb": awb})

    return {
        **state,
        "response": result
    }
