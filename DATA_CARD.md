# Data Card – SVC-15

## 1. Dataset Overview

This dataset contains synthetic logistics information
for the Courier Shipment Tracking & NDR Resolution Agent.

It is designed to simulate real-world courier operations
and failed delivery scenarios.

## 2. Data Generation

- Tool: Python Faker
- Language: Indian English
- Programming Language: Python
- Random Seed: 42
- Default Shipment Records: 200
- Format: CSV

## 3. Generated Files

| File | Description |
|---|---|
| customers.csv | Synthetic Indian customer records |
| shipments.csv | Shipment tracking information |
| delivery_attempts.csv | Delivery attempt records |
| ndr_cases.csv | Non-Delivery Report information |
| reattempt_requests.csv | Delivery reattempt requests |
| approvals.csv | Human approval records |

## 4. Data Features

- Indian customer names
- Indian city names
- Fictional phone numbers
- Delivery pincodes
- Courier company names
- Shipment values in INR
- Delivery failure reasons
- NDR resolution information
- Reattempt scheduling
- Human approval workflows

## 5. Data Relationships

- Customers connect to shipments using customer_id.
- Shipments connect to delivery attempts using shipment_id.
- Shipments connect to NDR cases using shipment_id.
- NDR cases connect to reattempt requests using ndr_id.
- Reattempt requests connect to approvals using request_id.

## 6. Privacy and Safety

- All records are synthetic.
- No real customer information is used.
- Phone numbers are fictional.
- No actual customer communication is performed.
- Address changes require human approval.
- Restricted actions must not execute without approval.

## 7. Limitations

- Synthetic records may not represent every real delivery scenario.
- Generated pincodes are illustrative.
- Shipment statuses are randomly assigned.
- This dataset is intended for development and testing.

## 8. Regenerating Data

Run:

python scripts/generate_data.py --rows 200

To generate a different number of records:

python scripts/generate_data.py --rows 500

## 9. Project Goal

The dataset supports shipment tracking, failed delivery
identification, NDR resolution, delivery reattempts,
and human approval workflows.