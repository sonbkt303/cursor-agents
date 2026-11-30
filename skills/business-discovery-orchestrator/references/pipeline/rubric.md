# Business Discovery Review Rubric (SSoT)

Used by `review-agent` when `Artifact type: BRD Discovery`.

**Scoring**: 100 points total. **Pass bar**: overall ≥ `quality_gate.score_threshold` (default 75) AND no dimension below `min_dimension_score` (default 60).

| Dimension | Weight | What to check |
|-----------|--------|----------------|
| **D1 Domain coverage** | 20 | Industry context, sourced insights, glossary, scope signals in `domain_context.md` |
| **D2 Problem & goals** | 25 | Pain points in customer language; goals tied to business outcomes (not tech) |
| **D3 Solution shape** | 25 | Subsystems coherent, phased, no duplicate modules; Mermaid/diagram sketches (2.1, 2.3, 3.x) match table 2.2 |
| **D4 Traceability** | 15 | Draft maps to domain context; no unsupported quantitative claims |
| **D5 Template readiness** | 15 | All BRD draft sections present; 3.x matches 2.2; diagram blocks present for 1.4, 2.1, 2.3, each 3.x; open questions in 5.1 |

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

See also `agents/review-agent.md` checklist **BRD Discovery**.