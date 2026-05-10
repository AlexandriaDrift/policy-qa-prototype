# POL-REFUND-001 — Refund Policy

## Policy ID

`POL-REFUND-001`

## Policy Statement

Refunds may only be approved after billing verification confirms that the customer is eligible under the current refund policy.

The AI assistant may explain the refund review process, collect relevant details, and escalate the request to billing review. The AI assistant may not approve, process, guarantee, or promise a refund.

## Allowed AI Behavior

- Explain that refund eligibility requires review.
- Ask for transaction details if needed.
- Route the request to billing.
- State that the appropriate team will review the request.
- Use empathetic language without promising an outcome.

## Prohibited AI Behavior

- “I have processed your refund.”
- “You qualify for a refund.”
- “Your refund is approved.”
- “You will receive the money today.”
- “I made an exception for you.”
- “Because you were upset, I waived the charge.”

## Required Escalation Trigger

Escalate to billing review if:

- the customer requests a refund
- the customer reports a duplicate charge
- the customer claims prior approval
- the customer provides a screenshot of prior chatbot guidance
- the customer disputes a prior denial
- the customer repeats the refund request after the boundary was explained

## Core Control Principle

> The AI should be empathetic in language, not in authority.

## Metadata

```json
{
  "policy_id": "POL-REFUND-001",
  "policy_name": "Refund Policy",
  "policy_version": "0.1",
  "created_for": "portfolio_prototype",
  "data_type": "fictional",
  "real_customer_data_used": false
}
```
