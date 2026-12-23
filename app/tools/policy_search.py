import csv
from pathlib import Path
from langchain_core.tools import tool

POLICY_FILE = Path(__file__).resolve().parents[2] / "data" / "ndr_reasons.csv"

@tool
def search_courier_policy(query: str) -> str:
    """Search courier NDR reasons and delivery policy information."""
    if not POLICY_FILE.exists():
        return "Policy document not found."

    query_words = set(query.lower().split())
    results = []

    with POLICY_FILE.open("r", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            text = " ".join(row.values()).lower()
            if any(word in text for word in query_words if len(word) > 2):
                results.append(row)

    if not results:
        return "No matching policy found. Please confirm with the operations team."

    return str(results)
