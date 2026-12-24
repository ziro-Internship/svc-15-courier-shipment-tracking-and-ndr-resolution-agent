from app.tools.example_tool import (
    get_tracking_status,
    get_ndr_list,
    update_reattempt,
    send_whatsapp_template,
    request_address_change,
    request_rto_decision,
)

from app.tools.policy_search import search_courier_policy

TOOLS = [
    get_tracking_status,
    get_ndr_list,
    update_reattempt,
    send_whatsapp_template,
    request_address_change,
    request_rto_decision,
    search_courier_policy,
]

NEEDS_APPROVAL = {
    "update_reattempt",
    "send_whatsapp_template",
    "request_address_change",
    "request_rto_decision",
}

__all__ = [
    "get_tracking_status",
    "get_ndr_list",
    "update_reattempt",
    "send_whatsapp_template",
    "request_address_change",
    "request_rto_decision",
    "search_courier_policy",
    "TOOLS",
    "NEEDS_APPROVAL",
]
