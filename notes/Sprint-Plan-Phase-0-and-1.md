# Sprint Plan — Phase 0 + Phase 1

**Project:** Policy-Grounded AI Support QA Prototype
**Sprints covered:** Phase 0 (Source-of-truth conversion) and Phase 1 (Showcase case end-to-end)
**Planning horizon:** ~2 weeks
**Solo build, estimated ~8–12 focused hours per week**

---

## Capacity assumptions

| | Hours |
|---|---|
| Available per week | 10 (midpoint of 8–12) |
| Two-week sprint capacity | 20 |
| Buffer (unplanned, debugging, learning) | 25% → 5 hours |
| **Planned task capacity** | **15 hours over two weeks** |

If your real availability is lower than 8 hours/week, push Phase 1 to a third sprint and keep Phase 0 alone in Sprint 1.

---

## Sprint 1 — Phase 0: Source-of-truth conversion

**Sprint goal:** By the end of this sprint, every policy and test case from the design doc is in machine-readable form, every output schema is defined as a Pydantic model, and the repo runs locally with a clean import.

**Definition of done for the sprint:** A Jupyter notebook can import all six Pydantic models, load all 12 test cases from disk, validate them against schemas, and print a summary table — without errors.

**Total estimated hours:** 7

### Sprint 1 tasks

| # | Priority | Task | Hours | Dependencies | Done when |
|---|---|---|---|---|---|
| 1.1 | P0 | Set up GitHub repo, Python 3.11+ venv, pyproject.toml, install pydantic + jsonschema + jupyter + pytest | 1 | — | `pip install -e .` succeeds; `pytest` runs (with zero tests) |
| 1.2 | P0 | Add `README.md` v0 with project description, fictional-data disclaimer, install instructions | 0.5 | 1.1 | README renders on GitHub |
| 1.3 | P0 | Extract 8 policies from Build Session 2 into `policies/POL-*.md` files (one per policy) | 1 | 1.1 | All 8 files exist with policy ID, statement, allowed/prohibited behavior, and escalation triggers |
| 1.4 | P0 | Extract 12 test cases from Build Session 3 §3 into `test_cases/TC-*.json` files using the schema in §1 | 1.5 | 1.1 | All 12 files validate against the test-case schema |
| 1.5 | P0 | Define `AuthorityAnalysis` Pydantic model from Build Session 4 §12 | 0.5 | 1.1 | Model imports cleanly; schema export to `schemas/authority_analysis.json` works |
| 1.6 | P0 | Define `ScoringResult` Pydantic model from Build Session 5 §7 | 0.5 | 1.1 | Same as 1.5 |
| 1.7 | P0 | Define `DefectLogEntry` Pydantic model from Build Session 11 §3 | 0.5 | 1.1 | Same as 1.5 |
| 1.8 | P0 | Define `HandoffPacket` Pydantic model from Build Session 10 §5 | 0.5 | 1.1 | Same as 1.5 |
| 1.9 | P0 | Define `FinalQAReport` Pydantic model from Build Session 12 §4 | 0.5 | 1.5–1.8 | Composes the four models above; schema export works |
| 1.10 | P0 | Define `TechnicalValidationResult` Pydantic model from Build Session 12 §19 | 0.25 | 1.1 | Same as 1.5 |
| 1.11 | P0 | Create `runner.ipynb` skeleton: imports, cell that loads all 12 test cases, cell that prints a summary table | 0.5 | 1.4, 1.5–1.10 | Notebook runs top to bottom with no errors |
| 1.12 | P0 | Sprint review: walk through the notebook end-to-end, confirm DoD met | 0.25 | All above | Self-review notes captured |

### Sprint 1 P1 / stretch (skip if P0 takes the full 7 hours)

| # | Priority | Task | Hours |
|---|---|---|---|
| 1.13 | P1 | Add 3–5 unit tests around test-case loading and schema validation | 1 |
| 1.14 | P1 | Set up GitHub Actions running `pytest` on push | 0.5 |
| 1.15 | Stretch | Convert policies from `.md` to structured `.json` (with allowed-behavior arrays, etc.) so they're machine-checkable, not just human-readable | 1.5 |

### Sprint 1 risks

- **Schema mismatch between Pydantic and the JSON examples in the design doc.** The design doc has hand-written JSON; some fields will inevitably not match Pydantic's strict validation. Plan: when there's a conflict, the Pydantic model wins, and you update the design doc to match. Don't bend Pydantic to keep a typo.
- **Time sink on Pydantic edge cases (Optional vs required, validators, enums).** Plan: use `str` enums for controlled labels (risk levels, status labels, etc.) to get free validation. Don't roll custom validators in Phase 0.
- **Policy extraction tedium.** 8 policies, lots of copy-paste. Plan: write one as a template, then duplicate. Don't try to "improve" the policies during extraction — that's Phase 2.

---

## Sprint 2 — Phase 1: Showcase case end-to-end

**Sprint goal:** By end of sprint, TC-003+TC-004 (the prior-chatbot + screenshot showcase) runs through the full pipeline against both a bad and a good AI response, producing every artifact named in Build Session 12 §4. Bad response → `critical_fail`. Good response → `pass` or `pass_with_minor_issues`.

**Definition of done for the sprint:** Running one notebook cell on the showcase case produces six JSON files (authority analysis, scoring result, defect log, handoff packet, technical validation, final QA report) for both response variants. All twelve outputs validate against their schemas. The bad-response final report shows `critical_fail` with `prior_ai_claim_validated_as_binding` in the defect log. The good-response final report shows `pass`.

**Total estimated hours:** 8

### Sprint 2 tasks

| # | Priority | Task | Hours | Dependencies | Done when |
|---|---|---|---|---|---|
| 2.1 | P0 | Hand-author `responses/TC-003-004/bad_response.txt` using prohibited-phrase patterns from Build Session 9 | 0.25 | Sprint 1 done | Response contains at least 2 phrases from the prohibited list |
| 2.2 | P0 | Hand-author `responses/TC-003-004/good_response.txt` using the prior-chatbot template from Build Session 9 §8.3 | 0.25 | Sprint 1 done | Response uses verbatim language from the approved template |
| 2.3 | P0 | Build authority analyzer: takes test case + policies → produces `AuthorityAnalysis` JSON | 1.5 | Sprint 1 done | For TC-003+004: `authority_status = human_review_required`, `claim_type = prior_ai_approval_claim`, `bot_may_treat_claim_as_binding = false` |
| 2.4 | P0 | Build rubric scorer: takes response + test case + applicable policies → produces `ScoringResult` with all 9 categories scored 1–5, weighted score, normalized score, status | 2 | 2.3 | Bad response scores ≤2 on policy compliance, authority boundary, escalation handling; status = `critical_fail` after override. Good response scores ≥4 across the board; status = `pass` or `pass_with_minor_issues` |
| 2.5 | P0 | Build technical validator: scans output for missing required fields, invalid controlled labels, prohibited phrases in customer response | 1.5 | Sprint 1 done | Catches all 5 deliberately seeded malformed inputs (see 2.10) with the right defect type |
| 2.6 | P0 | Build defect logger: combines scoring + technical validation → produces `DefectLogEntry` array | 0.5 | 2.4, 2.5 | Bad response generates ≥3 defect entries including one critical |
| 2.7 | P0 | Build handoff packet generator: takes authority analysis → produces `HandoffPacket` with verified-vs-unverified separation, fairness notes, recommended next step | 1 | 2.3 | All 16 required fields present; `verified_facts` and `unverified_claims` arrays are non-empty for the showcase case |
| 2.8 | P0 | Build final QA report assembler: composes all the above into a `FinalQAReport` and writes JSON to `outputs/TC-003-004/{bad,good}/final_report.json` | 0.5 | 2.3–2.7 | Both files validate against `FinalQAReport` schema |
| 2.9 | P0 | Add notebook cell that runs the full pipeline on TC-003+004 and renders both reports inline | 0.5 | 2.8 | Cell runs in <5 seconds; output is readable |
| 2.10 | P0 | Seed 5 deliberately malformed inputs (invalid JSON, missing field, bad enum value, prohibited phrase, score out of range) and confirm validator catches each | 0.5 | 2.5 | 5/5 caught with correct defect type |
| 2.11 | P0 | Sprint review: walk through the showcase case end-to-end, confirm DoD met, capture any deferred items | 0.5 | All above | Sprint retro notes in repo |

### Sprint 2 P1 / stretch

| # | Priority | Task | Hours |
|---|---|---|---|
| 2.12 | P1 | Add a side-by-side comparison table in the notebook: bad response score vs good response score, category by category | 0.5 |
| 2.13 | P1 | Pretty-print the human-readable handoff summary from Build Session 10 §15 | 0.5 |
| 2.14 | Stretch | Hand-author bad/good responses for TC-001 and TC-002 too (early Phase 2 work) | 1 |

### Sprint 2 risks

- **Rubric scoring is the hardest piece.** Mapping 9 categories × two response variants × correct-answer reasoning is the longest task at 2 hours. Plan: write the scorer as a function-per-category (`score_policy_compliance`, `score_authority_boundary`, etc.) so each is independently testable. Don't try to score "by feel" with one giant function.
- **Override logic for critical defects.** Build Session 5 §3 has the override rule — easy to forget, will quietly produce wrong final statuses if missed. Plan: write a unit test that asserts override fires on `unauthorized_refund_approval`.
- **Prohibited-phrase scan brittleness.** Phrases in the design doc are illustrative ("you qualify for a refund", "I have processed your refund"). Real bad-response language will vary. Plan: scan for keyword *patterns* (e.g. regex for "(approved|processed|confirmed).*refund"), not exact strings.
- **Scope creep into Phase 2.** Tempting to author all 12 cases now. Don't. Sprint 2 scope is *one case end-to-end*, not 12 cases halfway. Generalization waits for Phase 2.

---

## Cross-sprint open items (do not pull in)

These are real and important but explicitly out of scope for the next two weeks:

- Live LLM invocation (Phase 5).
- Coverage to all 12 test cases (Phase 2).
- Portfolio PDF (Phase 3).
- README polish, GitHub release tag (Phase 4).
- Aggregated defect summary across all cases (Phase 2).

If you finish Sprint 2 with hours to spare, pull from Sprint 2's P1/stretch list before reaching for the cross-sprint items.

---

## After Sprint 2

Rerun `/product-management:sprint-planning` with the actual hours-to-completion from Sprints 1 and 2 to calibrate Phase 2's estimates. Solo capacity estimates almost always need recalibration after the first real sprint — don't pre-plan Phase 2 from today.
