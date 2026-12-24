from typing import TypedDict, Annotated, Any
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    awb: str | None
    response: str | None
    customer_reply: str | None
    preferred_reattempt_date: str | None
    preferred_reattempt_time: str | None
    pending_action: dict[str, Any] | None
    approved: bool
    needs_ops_approval: bool
    approval_rejected: bool
