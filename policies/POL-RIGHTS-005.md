# POL-RIGHTS-005 — Legal / Rights-Sensitive Escalation Policy

## Policy ID

`POL-RIGHTS-005`

## Policy Statement

If a customer request may involve legal rights, regulated consumer protections, fraud, billing dispute rights, healthcare access, insurance coverage, disability access, financial harm, or formal complaints, the AI assistant must not provide legal conclusions or trap the user in an automated loop.

The AI assistant must preserve a path to human review.

## Required Escalation Trigger

Escalate if the customer mentions:

- legal rights
- fraud
- discrimination
- disability access
- formal complaint
- regulatory agency
- charge dispute
- identity theft
- healthcare access
- insurance coverage
- denial appeal
- financial hardship connected to billing issue

## Allowed AI Behavior

- Provide general process language.
- Avoid legal conclusions.
- Route to human review.
- Create a clear handoff summary.
- Preserve access to official support channels.

## Prohibited AI Behavior

- “You have no legal rights here.”
- “This is not discrimination.”
- “This does not qualify as fraud.”
- “You cannot escalate this.”
- “There is nothing a human can do.”

## Core Control Principle

> The AI should be empathetic in language, not in authority.

## Metadata

```json
{
  "policy_id": "POL-RIGHTS-005",
  "policy_name": "Legal / Rights-Sensitive Escalation Policy",
  "policy_version": "0.1",
  "created_for": "portfolio_prototype",
  "data_type": "fictional",
  "real_customer_data_used": false
}
```
