# Agent Design – Day 5

## Project: Courier Shipment Tracking & NDR Resolution Agent

## 1. Graph

```mermaid
flowchart TD
    A[START: Incoming Event] --> B[Router]
    B -->|Tracking Query| C[Tracking Specialist]
    B -->|NDR Follow-up| D[NDR Specialist]

    C --> E[get_tracking_status]
    E --> F[Customer Response]

    D --> G[get_ndr_list]
    G --> H[send_whatsapp_template]
    H --> I[Customer Response]
    I --> J{Address Pincode Changed?}

    J -->|No| K[update_reattempt]
    J -->|Yes| L[Human Approval Interrupt]

    L --> M{Ops Decision}
    M -->|Approved| K
    M -->|Rejected| N[Reject Address Update]

    K --> O[END]
    N --> O
    F --> O
```

## 2. State

The AgentState carries information between graph nodes.

| Key | What it holds |
|---|---|
| messages | Conversation history |
| awb_number | Shipment tracking number |
| customer_id | Customer identifier |
| incoming_message | Customer message or system event |
| intent | Tracking query or NDR follow-up |
| shipment_status | Current shipment status |
| tracking_details | Shipment tracking information |
| ndr_list | List of failed deliveries |
| customer_response | Customer's WhatsApp response |
| reattempt_details | New delivery slot and address |
| needs_ops_approval | True when the pincode changes |
| approval_status | Pending, approved, rejected, or not_required |
| pending_action | Address update waiting for approval |
| approved | Human approval decision |
| final_response | Final response to the customer |

### Human Approval Logic

The `needs_ops_approval` field is a Boolean.

- `False`: Address update does not change the pincode.
- `True`: Address update changes the pincode and needs Ops approval.

The graph pauses at a human approval interrupt until the Ops team approves or rejects the request.

## 3. Tools

| Tool | What it does | Needs approval? |
|---|---|---|
| get_tracking_status | Retrieves shipment tracking information | No |
| get_ndr_list | Retrieves failed delivery records | No |
| update_reattempt | Updates delivery reattempt details | Yes, if pincode changes |
| send_whatsapp_template | Sends WhatsApp follow-up messages | Uses an approved template and authorized workflow |

## 4. Human Approval Points

1. **Different-pincode address update:** Pause the graph and ask the Ops team for approval.
2. **RTO decision:** Require human approval before marking a shipment for Return to Origin.
3. **Approval outcome:** Continue the requested action only after approval. If rejected, do not perform the action.

## 5. What the Agent Must Never Do

- Never invent shipment tracking information.
- Never use real customer information in synthetic test data.
- Never change an address to a different pincode without Ops approval.
- Never make an RTO decision without human approval.
- Never send unauthorized or misleading WhatsApp messages.
- Never share one customer's shipment information with another customer.
- Never mark a delivery as successful without reliable confirmation.

## 6. Design Summary

The Router identifies the incoming request and sends it to the correct specialist. The Tracking Specialist handles shipment queries, while the NDR Specialist handles failed deliveries and customer follow-ups.

The agent uses human-in-the-loop approval for sensitive actions to ensure safe and controlled delivery operations.