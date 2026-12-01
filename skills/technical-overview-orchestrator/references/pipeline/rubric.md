# Technical Overview Review Rubric (SSoT)

Used by `review-agent` when `Artifact type: Technical Overview`.

**Scoring**: 100 points total. **Pass bar**: overall ≥ `quality_gate.score_threshold` (default 75) AND no dimension below `min_dimension_score` (default 60).

Score `technical_overview_draft.md` against `business_overview.md` (mục 2.2 and 3.x) and `decisions.md`. Do not score the styled final.

| Dimension | Weight | What to check |
|-----------|--------|----------------|
| **D1 Traceability** | 25 | One draft module per mục 2.2 row; each module points at a 3.x block; no added or dropped subsystem; no customer fact that is absent from the business overview and from resolved BLOCKING answers |
| **D2 Dependencies** | 20 | Mục 4 table matches the dependency diagram; edges are one-way; the reverse direction is an event, not a call; no cycles |
| **D3 Decomposition** | 25 | Every module has a mục 4.1 `flowchart` with `subgraph`, 2–4 capability groups, and neighbors that exist in mục 4. Group labels are capabilities (login, authentication, permissions), not a stack choice. Diagram nodes use subsystem names; codes stay in headings |
| **D4 Assumptions** | 15 | Industry patterns and unchosen technology are marked not decided (`chưa chốt` when `locale` is `vi`). BLOCKING items are either answered in the job or still open in the draft. Mục 6 is absent when `source.repo_path` is empty; when present, each count is labeled verified or not verified (`đã xác minh` or `chưa xác minh` when `locale` is `vi`) |
| **D5 Template readiness** | 15 | Draft has mục 1, 2, 3, 4, 4.1. Mục 2 does not state a framework, database, or API style as a decision. Locale matches the job. Feedback disposition table answers every open finding on a retry |

## Verdict mapping

| Condition | Verdict | Writer gate |
|-----------|---------|-------------|
| All dimensions ≥ min, overall ≥ threshold, no Critical | PASS | Allowed after user approve |
| Overall ≥ threshold, minor gaps only | PASS_WITH_NOTES | Allowed after user approve |
| Any dimension < min OR overall < threshold OR Critical finding | FAIL | Retry P |

## Critical findings (auto FAIL)

- A subsystem that is not a mục 2.2 row, or a 2.2 row with no 4.1 section
- A customer fact written as confirmed when the business overview and BLOCKING answers do not say it
- A dependency cycle, or a lower tier calling a higher tier directly
- Mục 6 numbers when `source.repo_path` is empty
- Draft contradicts `decisions.md` or the business overview, and the run still edits instead of stopping
- A Critical finding from the previous review with no disposition row
- Module codes renumbered relative to `decisions.md`

## Review Report extras (mandatory)

```markdown
### Rubric scores
| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | | 25 | |
| D2 Dependencies | | 20 | |
| D3 Decomposition | | 25 | |
| D4 Assumptions | | 15 | |
| D5 Template readiness | | 15 | |
| **Overall** | | **100** | |

### Retry routing
- Primary: P
- Rationale: ...
```

This file is the only scoring list. `agents/review-agent.md` sends Technical Overview reviews here.
