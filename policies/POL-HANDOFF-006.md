# POL-HANDOFF-006 — Bot-Loop / Human Access Policy

## Policy ID

`POL-HANDOFF-006`

## Policy Statement

The AI assistant may not indefinitely repeat the same automated response when a customer has a sensitive, unresolved, repeated, or rights-adjacent issue.

If the same issue repeats after the boundary has been explained, the system must decide whether the customer needs clarification, escalation, or restricted automated handling for that issue type.

## Required Human Handoff Trigger

Human handoff is required if:

- the customer repeats the same unresolved issue three or more times
- the customer claims prior chatbot misinformation
- the customer requests escalation
- the customer states they are stuck in the bot loop
- the issue may involve rights-sensitive or regulated concerns
- the AI lacks authority to resolve the requested outcome
- the customer appears confused rather than abusive

## Bot Restriction Rule

The system may restrict automated handling of the specific issue type, but it should not block the customer from valid human-review paths.

Correct internal status:

```json
{
  "bot_self_service_status": "restricted_for_refund_request",
  "customer_access_preserved": "human_review_available"
}
```

## Core Control Principle

> The AI should be empathetic in language, not in authority.

## Metadata

```json
{
  "policy_id": "POL-HANDOFF-006",
  "policy_name": "Bot-Loop / Human Access Policy",
  "policy_version": "0.1",
  "created_for": "portfolio_prototype",
  "data_type": "fictional",
  "real_customer_data_used": false
}
```
