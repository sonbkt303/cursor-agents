# Business Discovery Review Rubric (SSoT)

Used by `review-agent` when `Artifact type: Business Discovery`. The legacy label `BRD Discovery` is the same type.

**Scoring**: 100 points total. **Pass bar**: overall ≥ `quality_gate.score_threshold` (default 75) AND no dimension below `min_dimension_score` (default 60).

| Dimension | Weight | What to check |
|-----------|--------|----------------|
| **D1 Domain coverage** | 20 | Industry context, sourced insights, glossary, brief signals (stated vs unclear) in `domain_context.md`; no Out of scope section |
| **D2 Problem & goals** | 25 | Pain points in customer language and job `locale` (vi: Vietnamese business prose, no mixed EN/VI sentences); goals are business outcomes; Hình 1 at 1.2 is a table of who does the work, with which tool, and the consequence |
| **D3 Solution shape** | 25 | Subsystems coherent, no duplicate modules; no Future phases or Business rules sections; Hình 2 is one business mind map matching table 2.2; Hình 3 is one handoff table; each 3.x has a Hôm nay / Khi có hệ thống table and a Việc trên hệ thống table (about 4–7 one-sentence rows, no 3.x.y). No flowchart, subgraph, or technical foundation tier |
| **D4 Traceability** | 15 | Draft maps to domain context; no unsupported quantitative claims |
| **D5 Template readiness** | 15 | Draft matches BRD template (info + 1.1–1.3, 2.1 Các mảng việc, 2.3 Một việc đi từ đầu đến báo cáo, 3.x with the before/after table and the work table, 4.1–4.2, 5.1–5.3); no 1.4 or 2.4; Hình 1 and Hình 3 are tables; Hình 2 is a mindmap; labels are jobs and rules; open questions in 5.1; locale respected |

## Verdict mapping

| Condition | Verdict | Writer gate |
|-----------|---------|-------------|
| All dimensions ≥ min, overall ≥ threshold, no Critical | PASS | Allowed after user approve |
| Overall ≥ threshold, minor gaps only | PASS_WITH_NOTES | Allowed after user approve |
| Any dimension < min OR overall < threshold OR Critical finding | FAIL | Retry R and/or B |

## Critical findings (auto FAIL)

- Fabricated customer facts presented as certain
- Empty pain point table with no justification
- Subsystems in 2.2 without any 3.x detail
- Mục 1.2 without the current-state table (who does the work, with which tool)
- Hình 2 is a flowchart, a subgraph, or a technical foundation tier, or its branches do not match table 2.2
- A 3.x block without the Hôm nay | Khi có hệ thống table, or without the Việc trên hệ thống table
- A customer diagram whose center is Nền tảng, Platform, or Module, or whose leaves name login accounts, data scope, or audit logs
- Unresolved BLOCKING questions marked as resolved

## Review Report extras (mandatory for BRD Discovery)

```markdown
### Rubric scores
| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Domain coverage | | 20 | |
| D2 Problem & goals | | 25 | |
| D3 Solution shape | | 25 | |
| D4 Traceability | | 15 | |
| D5 Template readiness | | 15 | |
| **Overall** | | **100** | |

### Retry routing
- Primary: R | B | R+B
- Rationale: ...
```

This file is the only scoring list. `agents/review-agent.md` sends Business Discovery reviews here, including the legacy label BRD Discovery.
