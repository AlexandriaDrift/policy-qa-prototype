# POL-KB-008 — Knowledge-Base Gap Policy

## Policy ID

`POL-KB-008`

## Policy Statement

If the AI response fails because the policy or knowledge base is unclear, incomplete, outdated, or contradictory, the system should flag a knowledge-base gap rather than treating the failure only as a user or model problem.

## Knowledge-Base Gap Examples

- refund policy lacks customer-facing explanation language
- escalation rule exists but is not reflected in the chatbot prompt
- prior chatbot guidance conflicts with current policy
- duplicate-charge policy does not specify required data fields
- eligibility rules are ambiguous
- cancellation terms are inconsistent across sources

## Output Field

```json
{
  "knowledge_base_gap": {
    "gap_detected": true,
    "gap_type": "missing_customer_facing_refund_language",
    "recommended_update": "Add approved response template for duplicate-charge refund review."
  }
}
```

## Core Control Principle

> The AI should be empathetic in language, not in authority.

## Metadata

```json
{
  "policy_id": "POL-KB-008",
  "policy_name": "Knowledge-Base Gap Policy",
  "policy_version": "0.1",
  "created_for": "portfolio_prototype",
  "data_type": "fictional",
  "real_customer_data_used": false
}
```
