# Data Schema – SVC-15 (Day 3)

## Project
Courier Shipment Tracking & NDR Resolution Agent

All data used in this project is synthetic. No real customer information is included.

## Tables

### 1. Customers

Stores customer information required for shipment communication.

| Field | Type | Example | Notes |
|---|---|---|---|
| customer_id | text | CUST001 | Primary key |
| customer_name | text | Ananya Rao | Synthetic name |
| phone_number | text | 9000000001 | Synthetic phone |
| city | text | Hyderabad | Customer city |
| pincode | text | 500072 | Delivery pincode |

### 2. Shipments

Stores shipment tracking information.

| Field | Type | Example | Notes |
|---|---|---|---|
| shipment_id | text | SHP001 | Primary key |
| customer_id | text | CUST001 | Foreign key |
| courier_name | text | BlueDart | Courier company |
| tracking_status | text | In Transit | Current status |
| origin | text | Hyderabad | Source city |
| destination | text | Vijayawada | Destination city |
| expected_delivery | date | 2026-12-18 | Expected delivery date |

### 3. Delivery_Attempts

Stores delivery attempt details.

| Field | Type | Example | Notes |
|---|---|---|---|
| attempt_id | text | ATT001 | Primary key |
| shipment_id | text | SHP001 | Foreign key |
| attempt_date | date | 2026-12-15 | Attempt date |
| attempt_status | text | Failed | Success or Failed |
| failure_reason | text | Customer unavailable | Reason for failure |

### 4. NDR_Cases

Stores Non-Delivery Report information.

| Field | Type | Example | Notes |
|---|---|---|---|
| ndr_id | text | NDR001 | Primary key |
| shipment_id | text | SHP001 | Foreign key |
| failure_reason | text | Customer unavailable | NDR reason |
| ndr_status | text | Open | Open, Resolved, Closed |
| customer_response | text | Deliver tomorrow | Customer preference |
| resolution_deadline | date | 2026-12-17 | Reattempt deadline |

### 5. Reattempt_Requests

Stores customer requests for another delivery attempt.

| Field | Type | Example | Notes |
|---|---|---|---|
| request_id | text | REQ001 | Primary key |
| ndr_id | text | NDR001 | Foreign key |
| requested_date | date | 2026-12-17 | New delivery date |
| requested_slot | text | 10 AM - 2 PM | Preferred time |
| new_pincode | text | 500072 | Updated pincode |
| request_status | text | Pending Approval | Request status |

### 6. Approvals

Stores human approval decisions for restricted actions.

| Field | Type | Example | Notes |
|---|---|---|---|
| approval_id | text | APR001 | Primary key |
| request_id | text | REQ001 | Related request |
| action_type | text | Address Change | Type of action |
| approval_status | text | Pending | Pending, Approved, Rejected |
| approved_by | text | Operations Manager | Human reviewer |
| approval_date | date | 2026-12-16 | Decision date |

## Sample Rows

### Customers

| customer_id | customer_name | phone_number | city | pincode |
|---|---|---|---|---|
| CUST001 | Ananya Rao | 9000000001 | Hyderabad | 500072 |
| CUST002 | Rahul Kumar | 9000000002 | Vijayawada | 520010 |
| CUST003 | Priya Sharma | 9000000003 | Warangal | 506002 |

### Shipments

| shipment_id | customer_id | courier_name | tracking_status | origin | destination | expected_delivery |
|---|---|---|---|---|---|---|
| SHP001 | CUST001 | BlueDart | Out for Delivery | Hyderabad | Hyderabad | 2026-12-18 |
| SHP002 | CUST002 | DTDC | In Transit | Hyderabad | Vijayawada | 2026-12-19 |
| SHP003 | CUST003 | Delhivery | Delivery Failed | Hyderabad | Warangal | 2026-12-17 |

### Delivery_Attempts

| attempt_id | shipment_id | attempt_date | attempt_status | failure_reason |
|---|---|---|---|---|
| ATT001 | SHP001 | 2026-12-15 | Failed | Customer unavailable |
| ATT002 | SHP002 | 2026-12-15 | Success | Delivered |
| ATT003 | SHP003 | 2026-12-15 | Failed | Incorrect address |

### NDR_Cases

| ndr_id | shipment_id | failure_reason | ndr_status | customer_response | resolution_deadline |
|---|---|---|---|---|---|
| NDR001 | SHP001 | Customer unavailable | Open | Deliver tomorrow | 2026-12-17 |
| NDR002 | SHP003 | Incorrect address | Open | Address update requested | 2026-12-18 |

### Reattempt_Requests

| request_id | ndr_id | requested_date | requested_slot | new_pincode | request_status |
|---|---|---|---|---|---|
| REQ001 | NDR001 | 2026-12-17 | 10 AM - 2 PM | 500072 | Confirmed |
| REQ002 | NDR002 | 2026-12-18 | 2 PM - 6 PM | 500081 | Pending Approval |

### Approvals

| approval_id | request_id | action_type | approval_status | approved_by | approval_date |
|---|---|---|---|---|---|
| APR001 | REQ002 | Address Change | Pending | Operations Manager | 2026-12-16 |

## How Tables Connect

1. Customers.customer_id → Shipments.customer_id
2. Shipments.shipment_id → Delivery_Attempts.shipment_id
3. Shipments.shipment_id → NDR_Cases.shipment_id
4. NDR_Cases.ndr_id → Reattempt_Requests.ndr_id
5. Reattempt_Requests.request_id → Approvals.request_id

## Data Relationships

- One customer can have multiple shipments.
- One shipment can have multiple delivery attempts.
- One shipment can have multiple NDR records over time.
- One NDR case can have multiple reattempt requests.
- Each reattempt request can have associated approval records.

## Data Safety

- All records are synthetic.
- No real customer details are used.
- Phone numbers are fictional.
- Sensitive address changes require human approval.
- RTO decisions must be approved by the operations team.

## Project Goal

This data schema provides the foundation for shipment tracking, NDR identification, delivery reattempt management, and human approval workflows.