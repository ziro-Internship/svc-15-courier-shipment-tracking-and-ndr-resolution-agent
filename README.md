# SVC-15 · Courier Shipment Tracking & NDR Resolution Agent

An AI-powered logistics agent that helps courier franchise operators track shipments, follow up on failed deliveries, and reduce Return to Origin (RTO) cases.

Built as part of the **Ziro.digital 20-Day Agent Internship**.

## Who uses it

This agent is designed for:
- Courier franchise operators managing daily shipments and delivery operations.
- D2C businesses handling customer orders and courier deliveries.
- Logistics operations teams responsible for resolving failed deliveries.

These businesses often face delivery failures because customers are unavailable, phone numbers are unreachable, or delivery addresses are incorrect.

## What it does

- **Shipment Tracking:** Answers customer questions like "Where is my parcel?" by checking shipment tracking information.
- **NDR Resolution:** Identifies failed deliveries and follows up with customers to collect new delivery slots or updated address details.
- **Delivery Reattempt:** Helps arrange another delivery attempt based on customer responses.
- **Human Approval:** Requires operations team approval for address changes to different pincodes and RTO decisions.

## How it works

The agent receives a customer request and understands what action is needed.

It uses tools to retrieve shipment tracking information, identify NDR cases, and request delivery reattempts.

Important actions are paused for human approval before execution.

```text
START
  |
  v
Customer Request
  |
  v
AI Agent
  |
  v
Identify Required Action
  |
  v
Call Required Tool
  |
  v
Human Approval (if required)
  |
  v
Execute Approved Action
  |
  v
Agent Response
  |
  v
END
```

## Run it

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the environment

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and configure your preferred LLM provider if required.

The agent also supports offline rule-based operation without an LLM API key.

### 5. Generate sample data

```bash
python scripts/generate_data.py --rows 200
```

### 6. Run the agent

```bash
python -m app.graph
```

### 7. Run the API

```bash
uvicorn app.api:app --reload
```

API address: http://localhost:8000

## Tests and evaluations

Run tests:

```bash
pytest -q
```

Run evaluations:

```bash
python evals/run_evals.py
```

## Deployment

Run using Docker:

```bash
docker compose up --build
```

## Technology Stack

- Python
- LangChain
- LangGraph
- FastAPI
- Uvicorn
- Pydantic
- Git and GitHub

## Repository Structure

| Path | Purpose |
|---|---|
| `app/` | Agent application |
| `config/` | Configuration files |
| `data/` | Shipment and sample data |
| `evals/` | Agent evaluations |
| `scripts/` | Utility scripts |
| `tests/` | Test cases |
| `PROBLEM.md` | Problem and user requirements |
| `DATA_SCHEMA.md` | Data structure |
| `DATA_CARD.md` | Dataset information |
| `DESIGN.md` | Agent architecture |
| `requirements.txt` | Python dependencies |
| `.env.example` | Environment configuration template |

## Safety Rules

- Never expose API keys or passwords.
- Never commit `.env` files.
- Never share customer personal information.
- Address changes to a different pincode require operations team approval.
- RTO decisions require human approval.
- The agent must not execute restricted actions without the required approval.

## Project Goal

The main goal is to reduce delivery failures, minimize unnecessary RTO costs, improve customer communication, and save time for courier operations teams.

**Follow the build as this project develops throughout the Ziro.digital Agent Internship!**