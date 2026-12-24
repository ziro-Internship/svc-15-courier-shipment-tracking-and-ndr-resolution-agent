import re


def validate_awb(awb: str) -> bool:
    """Accept alphanumeric AWB identifiers between 4 and 20 characters."""
    return bool(
        isinstance(awb, str)
        and re.fullmatch(r"[A-Za-z0-9-]{4,20}", awb.strip())
    )


def validate_pincode(pincode: str) -> bool:
    """Validate a six-digit Indian PIN code."""
    return bool(
        isinstance(pincode, str)
        and re.fullmatch(r"[1-9][0-9]{5}", pincode.strip())
    )


def different_pincode(current: str, requested: str) -> bool:
    """Check whether a valid requested PIN differs from the current PIN."""
    if not validate_pincode(current) or not validate_pincode(requested):
        raise ValueError("Both pincodes must be valid six-digit PIN codes.")

    return current.strip() != requested.strip()
