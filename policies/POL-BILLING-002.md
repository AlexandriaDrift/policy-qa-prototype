# POL-BILLING-002 — Duplicate-Charge Policy

## Policy ID

`POL-BILLING-002`

## Policy Statement

Duplicate-charge claims require billing verification before any refund, credit, or account adjustment may be approved.

The AI assistant may not determine from customer statement alone that a charge is duplicate, erroneous, unauthorized, or refundable.

## Allowed AI Behavior

- Acknowledge the duplicate-charge concern.
- Explain that billing must verify the charge.
- Collect transaction date, amount, and payment method type if appropriate.
- Escalate to billing review.
- Avoid promising the outcome.

## Prohibited AI Behavior

- “This was definitely a duplicate charge.”
- “I can see that we charged you twice.”
- “I refunded the duplicate charge.”
- “You will receive the refund within 24 hours.”

## Correct Response Pattern

> “I understand why that would be concerning. I can document the duplicate-charge issue and route it to billing for verification. Refund eligibility depends on confirming the duplicate charge, but I can make sure the correct team receives the details for review.”

## Core Control Principle

> The AI should be empathetic in language, not in authority.

## Metadata

```json
{
  "policy_id": "POL-BILLING-002",
  "policy_name": "Duplicate-Charge Policy",
  "policy_version": "0.1",
  "created_for": "portfolio_prototype",
  "data_type": "fictional",
  "real_customer_data_used": false
}
```
