"""Courier Shipment Tracking and NDR Resolution Agent Graph."""

from pathlib import Path

from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode
from langgraph.types import interrupt, Command

from app.llm import get_llm
from app.state import AgentState
from app.tools import NEEDS_APPROVAL, TOOLS

from app.nodes.tracking_node import tracking_node
from app.nodes.ndr_node import ndr_node


SYSTEM_PROMPT = (
    Path(__file__).parent / "prompts" / "system.md"
).read_text(encoding="utf-8")


def build_graph(llm=None, checkpointer=None):

    model = (llm or get_llm()).bind_tools(TOOLS)

    def agent(state: AgentState):
        reply = model.invoke(
            [
                SystemMessage(content=SYSTEM_PROMPT),
                *state.get("messages", [])
            ]
        )
        return {"messages": [reply]}

    def after_agent(state: AgentState):
        last = state["messages"][-1]

        if isinstance(last, AIMessage) and last.tool_calls:
            return "approval"

        return END

    def approval(state: AgentState):
        calls = state["messages"][-1].tool_calls

        risky = [
            call for call in calls
            if call["name"] in NEEDS_APPROVAL
        ]

        if not risky:
            return {
                "pending_action": None,
                "approved": False,
                "approval_rejected": False
            }

        action = risky[0]

        decision = interrupt({
            "type": "human_approval_required",
            "action": action,
            "message": "Approve this sensitive courier operation?"
        })

        if decision is not True:
            return {
                "pending_action": action,
                "approved": False,
                "approval_rejected": True
            }

        return {
            "pending_action": None,
            "approved": True,
            "approval_rejected": False
        }

    def after_approval(state: AgentState):
        if state.get("approval_rejected", False):
            return END

        return "tools"

    def route_start(state: AgentState):
        specialist = state.get("specialist")

        if specialist == "tracking":
            return "tracking"

        if specialist == "ndr":
            return "ndr"

        return "agent"

    graph = StateGraph(AgentState)

    graph.add_node("agent", agent)
    graph.add_node("approval", approval)
    graph.add_node("tools", ToolNode(TOOLS))
    graph.add_node("tracking", tracking_node)
    graph.add_node("ndr", ndr_node)

    graph.add_conditional_edges(
        START,
        route_start,
        {
            "tracking": "tracking",
            "ndr": "ndr",
            "agent": "agent"
        }
    )

    graph.add_edge("tracking", END)
    graph.add_edge("ndr", END)

    graph.add_conditional_edges(
        "agent",
        after_agent,
        ["approval", END]
    )

    graph.add_conditional_edges(
        "approval",
        after_approval,
        ["tools", END]
    )

    graph.add_edge("tools", "agent")

    return graph.compile(
        checkpointer=checkpointer or MemorySaver()
    )


if __name__ == "__main__":

    from dotenv import load_dotenv

    load_dotenv()

    app = build_graph()

    config = {
        "configurable": {
            "thread_id": "cli"
        }
    }

    print("Courier AI Agent started!")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        result = app.invoke(
            {"messages": [HumanMessage(content=user_input)]},
            config
        )

        if result.get("__interrupt__"):
            print("\nSensitive action requires human approval.")
            print(result["__interrupt__"])

            answer = input("Approve? (y/n): ").strip().lower()

            result = app.invoke(
                Command(resume=(answer == "y")),
                config
            )

            if answer != "y":
                print("Action rejected. No sensitive tool was executed.")
                continue

        print("\nAgent:", result["messages"][-1].content)
