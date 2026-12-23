"""Offline LLM for testing the courier shipment agent."""

import os
import re
import uuid

from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    ToolMessage,
)


class OfflineLLM:
    """Rule-based model for testing courier agent workflows."""

    def bind_tools(self, _tools):
        return self

    def invoke(self, messages: list[BaseMessage]) -> AIMessage:
        last = messages[-1]

        if isinstance(last, ToolMessage):
            return AIMessage(content=f"Here is what I found: {last.content}")

        text = last.content if isinstance(last, HumanMessage) else ""
        text = text if isinstance(text, str) else str(text)

        # Check whether the user is asking about a previously shared AWB.
        recall_question = re.search(
            r"\b(what was|which|remember|previously|earlier).*\bawb\b",
            text,
            re.I,
        )

        if recall_question:
            for message in reversed(messages[:-1]):
                if isinstance(message, HumanMessage):
                    previous = str(message.content)
                    awb = _extract_awb(previous)
                    if awb:
                        return AIMessage(
                            content=f"The AWB number you shared earlier is {awb}."
                        )

            return AIMessage(
                content="I couldn't find an AWB number in our previous messages."
            )

        # Search courier policies when policy-related questions are asked.
        if re.search(
            r"\b(policy|policies|reattempt limit|how many times|"
            r"reason code|ndr reason|delivery failure reason)\b",
            text,
            re.I,
        ):
            return _call("search_courier_policy", {"query": text})

        # Check NDR requests.
        if re.search(r"\bndr\b|\bfailed deliveries\b", text, re.I):
            return _call("get_ndr_list", {})

        # Extract AWB from the current message.
        awb = _extract_awb(text)

        if awb:
            return _call("get_tracking_status", {"awb": awb})

        reattempt = re.search(
            r"(?:reattempt|reschedule)\s+([A-Za-z0-9-]+)\s+(?:for|at)\s+(.+)",
            text,
            re.I,
        )

        if reattempt:
            return _call(
                "update_reattempt",
                {
                    "awb": reattempt.group(1),
                    "slot": reattempt.group(2).strip(),
                },
            )

        whatsapp = re.search(
            r"(?:send|prepare)\s+whatsapp\s+(?:message\s+)?(?:for\s+)?"
            r"([A-Za-z0-9-]+)\s*[:,-]\s*(.+)",
            text,
            re.I,
        )

        if whatsapp:
            return _call(
                "send_whatsapp_template",
                {
                    "awb": whatsapp.group(1),
                    "template": whatsapp.group(2).strip(),
                },
            )

        return AIMessage(
            content=(
                "Hello! I can help track shipments, check open NDR cases, "
                "search courier policies, request delivery reattempts, "
                "and prepare WhatsApp follow-ups. Please provide your AWB number."
            )
        )


def _extract_awb(text: str) -> str | None:
    match = re.search(
        r"\b(?:awb|tracking)\s*(?:number|no\.?|#)?\s*"
        r"(?:(?:is|:|#|-)\s*)?([A-Za-z0-9][A-Za-z0-9-]{3,})\b",
        text,
        re.I,
    )

    if not match:
        return None

    value = match.group(1)

    if value.lower() in {"i", "my", "the", "number", "is"}:
        return None

    return value


def _call(name: str, args: dict) -> AIMessage:
    return AIMessage(
        content="",
        tool_calls=[
            {
                "name": name,
                "args": args,
                "id": f"call_{uuid.uuid4().hex[:8]}",
            }
        ],
    )


def get_llm():
    model = os.getenv("LLM_MODEL", "").strip()

    if not model:
        return OfflineLLM()

    from langchain.chat_models import init_chat_model

    return init_chat_model(model, temperature=0)
