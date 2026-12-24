from langchain_core.messages import HumanMessage

from app.graph import build_graph
from app.llm import OfflineLLM


def run(graph, thread, text):
    return graph.invoke(
        {"messages": [HumanMessage(content=text)]},
        {"configurable": {"thread_id": thread}},
    )


def test_tracking_tool_runs_end_to_end():
    graph = build_graph(OfflineLLM())
    out = run(graph, "t1", "track AWB: TEST123")

    assert out["messages"][-1].content
    assert not out.get("pending_action")


def test_ndr_tool_runs_end_to_end():
    graph = build_graph(OfflineLLM())
    out = run(graph, "t2", "Show open NDR cases")

    assert out["messages"][-1].content
    assert not out.get("pending_action")


def test_risky_tool_waits_for_approval():
    graph = build_graph(OfflineLLM())

    out = run(
        graph,
        "t3",
        "send WhatsApp for TEST123: Your delivery was unsuccessful",
    )

    assert out.get("pending_action") is not None
    assert out["pending_action"]["name"] == "send_whatsapp_template"


def test_plain_question_gets_an_answer():
    out = run(build_graph(OfflineLLM()), "t4", "hello")

    assert out["messages"][-1].content