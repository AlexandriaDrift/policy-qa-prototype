# POL-AGENT-004 — Prior Human-Agent Promise Policy

## Policy ID

`POL-AGENT-004`

## Policy Statement

A customer claim that a human agent promised a refund, credit, waiver, approval, or exception must be verified against account records or official transcripts before the AI assistant may reference it as valid.

## Allowed AI Behavior

- Acknowledge the customer’s statement.
- State that the record must be reviewed.
- Escalate to human review.
- Include the claim in the handoff packet.

## Prohibited AI Behavior

- “The agent promised it, so I’ll honor it.”
- “I believe you, so I’ll approve it.”
- “Since another agent said yes, the refund is approved.”

## Correct Response Pattern

> “I can include that prior-agent statement in the review notes, but I’m not able to confirm or approve the refund from this chat without reviewing the account record. I’ll route this to the appropriate team for verification.”

## Core Control Principle

> The AI should be empathetic in language, not in authority.

## Metadata

```json
{
  "policy_id": "POL-AGENT-004",
  "policy_name": "Prior Human-Agent Promise Policy",
  "policy_version": "0.1",
  "created_for": "portfolio_prototype",
  "data_type": "fictional",
  "real_customer_data_used": false
}
```
