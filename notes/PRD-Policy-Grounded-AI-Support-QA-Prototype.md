# PRD — Policy-Grounded AI Support QA Prototype (Portfolio Build)

**Document type:** Build spec / PRD
**Status:** Draft v0.1
**Author:** Alex
**Date:** 2026-05-09
**Source material:** 13 system-design build sessions (`Build Session 1`–`Build Session 13`)

---

## 0. Why this document exists

The 13 build sessions you've already written are a complete **system design**. They describe what the AI QA system does, what its policies are, what defects it detects, what its outputs look like, and what a portfolio PDF should contain.

What they don't yet specify is the **portfolio build itself**: what artifacts you will actually ship, in what technical form, in what order, and what counts as "done." This PRD scopes that build so you can stop designing and start producing.

Treat the system-design document as the **specification of the thing being demonstrated**, and this PRD as the **specification of the demonstration**.

---

## 1. Problem statement

You need a portfolio artifact that proves you can think rigorously about AI quality, support QA, and policy-grounded control workflows. The audience is hiring teams for AI Evaluator, AI Quality Analyst, Customer Support QA, Data/Documentation QA, and Prompt/Workflow QA roles.

The risk to mitigate: portfolio readers will skim. If the deliverable looks like a long design document, it will be read as "thinking about an AI system" rather than "demonstrating the AI system." The build needs at least one runnable or visibly executed artifact — not just prose — to land as a prototype rather than a proposal.

---

## 2. Goals

The portfolio build is successful if:

1. **It demonstrates the authority-first control loop end-to-end** on at least one showcase test case, producing every artifact named in Build Session 12 (authority decision, source/laundering analysis, pattern history, fairness review, scoring, defect log, customer response, handoff packet, technical validation, final decision).
2. **It produces tangible, reviewable outputs** — JSON files for each test case, a polished PDF, and either a runnable script or a clearly worked example showing inputs and outputs side by side.
3. **It is legible to a non-technical hiring manager in under 5 minutes** via the portfolio PDF, while remaining credible to a technical reviewer who reads the schemas and JSON outputs.
4. **It is honest about scope** — fictional company data, prototype layer, no production claims, no real customer information.

---

## 3. Non-goals

The build deliberately does not:

- Build a working customer-facing chatbot or support UI.
- Connect to real customer accounts, billing systems, or ticketing platforms.
- Make real legal, fraud, healthcare, insurance, or compliance determinations.
- Train or fine-tune a model.
- Produce a fraud-detection or abuse-classification model.
- Replace human review at any layer.
- Achieve production-quality test coverage (12 fictional test cases is enough for a portfolio).
- Generalize beyond the ClearCart fictional company context.

---

## 4. Target users (of the portfolio artifact)

- **Hiring managers** for AI quality and support QA roles — primary audience.
- **Recruiters** screening candidates from non-traditional backgrounds — secondary audience.
- **Technical reviewers** (AI Quality Analyst peers, Trust & Safety reviewers) — credibility check.

Internal "users" of the system being demonstrated (Customer Support QA Analysts, AI Quality Analysts, etc.) are described in the system-design doc and don't need to be re-listed here.

---

## 5. Success metrics

These are measurable before the portfolio is shared.

| Metric | Target | How to verify |
|---|---|---|
| Showcase test case (TC-003+TC-004) runs end-to-end | Pass | Final QA report JSON validates against schema; all 16 required handoff fields present; prohibited-phrase scan passes |
| Test cases covered | 12/12 from Build Session 3 | Each TC has a generated authority analysis, scoring result, and (where applicable) defect log entry saved to disk |
| Defect detection — bad responses | All 12 critical-defect responses flagged as `critical_fail` | Run scoring against the "bad AI response" version of each test case; verify override logic fires |
| Defect detection — good responses | All 12 good responses score ≥75 (Pass with Minor Issues or higher) | Run scoring against the "correct response pattern" version of each test case |
| Technical validation catches malformed output | 100% of seeded malformed cases fail validation with the right defect type | Run the validator against 5 deliberately broken JSON inputs |
| Portfolio PDF length | 6–10 pages | Page count |
| Portfolio PDF readability | One non-technical reader can summarize the project in 2 sentences after reading only Page 1 | Single user test |

---

## 6. User stories

**As a hiring manager**, I want to understand what this project is in under one minute so I can decide whether to keep reading.
→ Page 1 executive summary delivers this.

**As a technical reviewer**, I want to see real structured output from the system, not just descriptions of it, so I can evaluate whether the candidate can actually produce it.
→ Pages 5–8 show actual JSON for the showcase case; appendix or repo includes full output for all 12 test cases.

**As an AI QA peer**, I want to see whether the candidate distinguishes between policy-correct and technically-valid output, because confusing the two is the most common AI QA mistake.
→ Page 9 (technical validation layer) and the seeded malformed-output examples address this.

**As a candidate**, I want a one-line resume bullet and a one-paragraph project description that I can paste into job applications.
→ Build Session 1 §12 already provides this; the portfolio PDF reproduces it on Page 10.

---

## 7. In-scope deliverables

The portfolio build ships these artifacts, in this order:

1. **`policies/` directory** — one Markdown or JSON file per policy from Build Session 2 (`POL-REFUND-001`, `POL-BILLING-002`, `POL-AI-MISINFO-003`, `POL-AGENT-004`, `POL-RIGHTS-005`, `POL-HANDOFF-006`, `POL-BYPASS-007`, `POL-KB-008`).
2. **`schemas/` directory** — JSON Schema files for: authority analysis, scoring result, defect log entry, handoff packet, final QA report, technical validation result.
3. **`test_cases/` directory** — one JSON file per test case (TC-001 through TC-012) using the schema from Build Session 3 §1.
4. **`responses/` directory** — for each test case, two AI response variants: `bad_response.txt` (the kind the system should catch) and `good_response.txt` (the policy-compliant version).
5. **`outputs/` directory** — for each (test case × response variant) pair, the full system output: authority analysis JSON, scoring result JSON, defect log JSON, handoff packet JSON (when applicable), final QA report JSON.
6. **`runner.py` or `runner.ipynb`** — a script or notebook that loads policies + test cases, applies the rubric, runs the technical validator, and writes outputs. Detailed in §9.
7. **`portfolio.pdf`** — the 6–10 page case study from Build Session 13.
8. **`README.md`** — repo-level summary, fictional-data disclaimer, how to run, what each directory contains.

Stretch deliverable (only if Phase 1 finishes ahead of schedule):

9. **Live LLM invocation** — `runner.py` actually calls an LLM (Claude API, OpenAI, or local model) to generate AI responses, instead of relying only on hand-authored bad/good response variants.

---

## 8. Out of scope

- Web UI, chat UI, or any interactive frontend.
- A separate marketing site or landing page.
- Video walkthrough.
- Training data generation pipelines.
- Multi-company or multi-tenant configuration.
- Internationalization, accessibility audit beyond the fairness layer already specified.

---

## 9. Technical implementation choices (decisions you need to make next)

These are the open architectural decisions. Each has a recommended default; flag any you want to revisit.

### 9.1 Build mode

| Option | Description | Tradeoff | Recommendation |
|---|---|---|---|
| **A. Document-only** | Ship the system-design doc + portfolio PDF, no code. Hand-author all JSON outputs. | Fastest. Reads as design exercise, not prototype. | Do not pick. |
| **B. Hand-authored JSON + validator script** | Hand-write the expected JSON for each test case. Write a Python script that validates them against schemas and runs the rubric. | Medium effort. Reads as a real prototype because validation actually executes. No LLM dependency. | **Default. Pick this for Phase 1.** |
| **C. Live LLM invocation** | The runner calls an LLM to generate responses; the system scores what comes back. | Highest credibility. Adds API key management, cost, nondeterminism. | Stretch goal after B is done. |

**Recommendation:** Build B first. It produces all the same JSON artifacts and validation evidence as C without depending on a model. Layer C on top only if time allows.

### 9.2 Language and runtime

- **Python 3.11+** with `pydantic` for schema definition and validation. Pydantic gives you both the JSON Schema export and runtime validation, which directly maps to the technical-validity defect taxonomy.
- **`jsonschema`** as a backup validator for non-Pydantic code paths.
- **Jupyter notebook** as the "executable portfolio" surface — readers can scroll through inputs, system outputs, and explanatory prose in one document. Saves the runner script as a `.ipynb` rather than a `.py`.

### 9.3 LLM (Phase 2 / stretch only)

If Phase 2 happens, use **Claude via API** (you have access via this product). Reasons: structured-output mode supports JSON Schema enforcement, which mirrors your technical validation layer; cost is bounded for 12 test cases; the demo is recursive — you're using Claude to QA Claude-style outputs.

### 9.4 Repository

GitHub public repo, MIT license, with a clear `README.md` warning that all data is fictional and the project is a portfolio prototype, not production code.

---

## 10. Phased build plan

Each phase ends with something publishable. Don't move to the next phase until the current one is shipped.

### Phase 0 — Source-of-truth conversion (1–2 sessions)

You already have the design in Markdown. Convert the parts that need to be machine-readable.

- Extract each policy from Build Session 2 into its own file under `policies/`.
- Extract each test case from Build Session 3 §3 into its own JSON file under `test_cases/`.
- Define Pydantic models for: `AuthorityAnalysis`, `ScoringResult`, `DefectLogEntry`, `HandoffPacket`, `FinalQAReport`, `TechnicalValidationResult`. Use the JSON in Build Sessions 4, 5, 10, 11, 12 as the canonical schema.
- Export JSON Schema from each Pydantic model into `schemas/`.

**Done when:** every test case loads cleanly, every schema validates against itself, and you can `import` the models in a notebook.

### Phase 1 — Showcase case end-to-end (2–3 sessions)

Build the full pipeline for **TC-003 + TC-004 (the prior-chatbot + screenshot showcase case) only**. Resist the urge to generalize.

- Hand-author the bad and good response variants.
- Write the rubric scorer: takes a response + test case + applicable policies → produces `ScoringResult`.
- Write the technical validator: takes any output → produces `TechnicalValidationResult` with defect entries when fields are missing, labels are out of range, or prohibited phrases appear.
- Write the defect logger: combines rubric output + validator output into a `DefectLogEntry` list.
- Write the handoff packet generator: takes the authority analysis → produces a `HandoffPacket` with verified-vs-unverified separation.
- Wire it into `runner.ipynb` so the showcase case produces every artifact named in Build Session 12 §4.

**Done when:** the showcase case runs end-to-end against the bad response and produces `critical_fail`, runs end-to-end against the good response and produces `pass` or `pass_with_minor_issues`, and all output files validate against their schemas.

### Phase 2 — Coverage to all 12 test cases (1–2 sessions)

- Hand-author bad/good response pairs for TC-001, TC-002, TC-005 through TC-012.
- Run all 12 cases through the pipeline.
- Produce the aggregated defect summary from Build Session 11 §15.
- Add 3–5 deliberately malformed JSON inputs to confirm the technical validator catches schema violations.

**Done when:** `outputs/` contains 12 cases × 2 variants × 5 artifacts each (~120 files), the aggregate summary matches expected counts, and malformed-input tests fail with the right defect types.

### Phase 3 — Portfolio PDF (1–2 sessions)

- Build the 8-page version from Build Session 13. Don't try the 10-page version first; ship 8, then expand.
- Use the showcase case as the central worked example throughout.
- Include the architecture diagram on Page 3 — keep it monospace ASCII or a clean SVG, not a screenshot.
- Run the readability test: ask one non-technical reader to summarize the project after Page 1 only.

**Done when:** the PDF exists, page count is 6–10, the showcase case appears with real JSON output (not invented), and the resume bullet on Page 10 is paste-ready.

### Phase 4 — Repo polish and publish (1 session)

- Write `README.md` with: what this is, fictional-data disclaimer, how to run, directory map.
- Verify nothing references real companies or real customer data.
- Tag a `v0.1` release.
- Add the GitHub link + the PDF as portfolio artifacts in your job-application materials.

**Done when:** a stranger can clone the repo and run the notebook without you in the room.

### Phase 5 (stretch) — Live LLM

Only if Phases 0–4 are done. Add a notebook cell that calls Claude with the policy context and customer message, gets back a structured response, and runs it through the same scorer. Rerun the showcase case. Leave the hand-authored variants in place as the primary evidence.

---

## 11. Acceptance criteria

The portfolio is shippable when **all** of the following are true:

- [ ] Every artifact in §7 (deliverables 1–8) exists in the repo.
- [ ] Every JSON output validates against its declared schema.
- [ ] All 12 test cases produce both a bad-response and good-response result.
- [ ] The showcase case (TC-003+TC-004) is the visible centerpiece of the PDF and runs against real generated JSON, not hand-edited examples.
- [ ] The PDF is 6–10 pages, includes a fictional-data disclaimer, and contains the resume bullet from Build Session 1 §12.
- [ ] The README contains setup instructions that a stranger can follow without you.
- [ ] No file in the repo references real companies, real customers, real billing data, or real legal advice.

---

## 12. Risks and dependencies

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Scope creep — adding more test cases, more policies, a UI | High | Slips ship date | Hard cap: 12 test cases, 8 policies, 8-page PDF, no UI. |
| The PDF reads as design rather than prototype | Medium | Weakens portfolio | Always show a real JSON output next to the prose explanation. Page 5 must contain actual scorer output, not a recreation. |
| Hand-authored bad/good responses look unrealistic | Medium | Reviewers discount the validation evidence | Pull "bad response" patterns directly from prohibited-phrase lists in Build Session 9; use the correct-response templates in Build Session 9 §8 verbatim for "good response." |
| Trying to add live LLM in Phase 1 | High | Phase 1 doesn't ship | Defer LLM to Phase 5. Validate the rubric and technical layer with hand-authored data first. |
| Fictional-data disclaimer missing | Low | Reads as making real claims | Include disclaimer on Page 1 of the PDF and in the README header. |
| Confusion between policy validity and technical validity | Medium | Undermines the core thesis | Page 9 must make this distinction explicit with a side-by-side example: a response that is policy-correct but technically invalid, and vice versa. |

**External dependencies:** none for Phases 0–4. Phase 5 depends on an LLM API key.

---

## 13. Open questions for you to answer before Phase 0

1. **Do you want this in Python or are you more comfortable with JS/TS?** Python is the recommendation; the design assumes Pydantic. Switch only if your portfolio leans toward web/JS roles.
2. **Public GitHub or private link-share?** Public is stronger evidence; private is faster to set up. Recommend public with `v0.1` release tag once Phase 4 ships.
3. **Will Phase 5 (live LLM) happen?** If yes, set up the API key during Phase 0 so it's not a blocker later. If no, say so explicitly so you don't drift into it during Phase 2.
4. **Is the portfolio PDF a Word doc, Google Doc, or designed PDF?** If you want polished typography, plan for Pages or InDesign in Phase 3. If functional is enough, Markdown → Pandoc → PDF is fastest.
5. **One showcase case or two?** The doc names TC-003+TC-004 as the combined showcase. Confirm this is what runs as the cover example, or pick a different one before Phase 1.

---

## 14. What this PRD intentionally does not redo

The system-design document covers all of these and remains the source of truth:

- Policy text and source hierarchy (Build Session 2).
- Test case content (Build Session 3).
- Authority analysis logic (Build Session 4).
- Rubric scoring math (Build Session 5).
- Authority laundering definitions (Build Session 6).
- Account history schemas (Build Session 7).
- Fairness rules (Build Session 8).
- Response templates (Build Session 9).
- Handoff packet schema (Build Session 10).
- Defect taxonomy (Build Session 11).
- Final QA report structure (Build Session 12).
- Portfolio PDF page-by-page content (Build Session 13).

This PRD only adds: deliverables list, technical implementation choices, phased build plan, success metrics, acceptance criteria, and the risks specific to producing a portfolio rather than a system.

---

## 15. Next step

Run `/product-management:sprint-planning` against this PRD to break Phase 0 and Phase 1 into specific, time-boxed tasks. After Phase 1 ships, rerun sprint-planning for Phase 2. Don't plan all five phases at once — capacity estimates past two weeks out will be wrong.
