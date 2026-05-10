# Policy-Grounded AI Support QA System

A prototype control layer for detecting when customer-service AI crosses from empathetic language into unauthorized business action.

> **All data is fictional.** This project does not connect to real customer accounts, process real refunds, or make legal/compliance determinations. It is a portfolio prototype.

## What this is

Customer-service AI systems can drift from empathetic language into unauthorized actions like approving refunds, confirming eligibility, or treating prior chatbot statements as binding authority. This prototype demonstrates an authority-first QA workflow: it evaluates AI-generated customer-support responses against fictional company policy, source hierarchy, account/session history, fairness controls, and technical validation requirements before approving the response or generating a human handoff packet.

Core control principle: *the AI should be empathetic in language, not in authority.*

## Status

Portfolio prototype, v0.1. Phase 0 (source-of-truth) and Phase 1 (showcase case) under active build. See `notes/` for the PRD and sprint plan.

## Install

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Run tests

```bash
pytest
```

## Run the smoke check on the rubric scorer

```bash
python -m policy_qa.scorer
```

## Project structure

```
policy-qa-prototype/
├── pyproject.toml
├── README.md
├── policies/                  # 8 fictional policy files (Build Session 2)
├── schemas/                   # JSON Schema exports (POL-9..POL-14)
├── test_cases/                # 12 fictional test cases (POL-8)
├── responses/                 # bad/good AI response variants
├── outputs/                   # generated JSON per (case × variant)
├── src/policy_qa/
│   ├── scorer.py              # rubric scoring + override logic (POL-20)
│   ├── models.py              # Pydantic models (POL-9..POL-14)
│   ├── authority.py           # authority analyzer (POL-19)
│   ├── validator.py           # technical validator (POL-21)
│   ├── defects.py             # defect logger (POL-22)
│   └── handoff.py             # handoff packet generator (POL-23)
├── tests/                     # pytest tests
└── runner.ipynb               # notebook entry point
```

## License

MIT.
