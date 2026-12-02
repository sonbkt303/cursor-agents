# Module Design Review Rubric (SSoT)

Used by `review-agent` when `Artifact type: Module Design`.

Score **each** draft file. Then set the **module gate**. Do not score styled finals. Do not score `platform_proposal.md`, `platform_decisions.md`, `api_contract_proposal.md`, `api_contract.md`, `coding_convention_proposal.md`, `coding_conventions.md`, or `choice_proposal.md` (the user accepts those files).

**Pass bar for one file**: overall ≥ `quality_gate.score_threshold` (default 75) AND no dimension below `min_dimension_score` (default 60) AND no Critical on that file.

**Module gate PASS** when every scored file passes and the cross-file checks pass. **PASS_WITH_NOTES** when every file is at or above the bar and the only leftovers are Suggestions. **FAIL** when any file fails or a cross-file Critical applies.

## Module overview (`module_overview_draft.md`)

| Dimension | Weight | What to check |
|-----------|--------|----------------|
| **D1 Traceability** | 25 | One catalog row per 4.1 group of this `Mxx` only. Status matches `scope.features`. No added or dropped group. Links name the business 3.x and technical 4.1 sections. No copied paragraphs |
| **D2 Platform fit** | 20 | Accepted platform rows are cited by ID and not reopened. A deferred frontend ID is absent. Their Chosen value is not copied into mục 3. A module decision is a parameter of an accepted row, or a choice shared by two or more features, and it has one rejected option. A single-feature choice is absent. No second value for an accepted stack row. When `api_contract.md` is accepted, the overview does not invent a second envelope |
| **D3 Data ownership** | 25 | Logical ER names an entity for every group, including deferred. Deferred entities have no columns. The table index lists table, owner, and status, and does not repeat columns. Every in-scope table appears once |
| **D4 Scope** | 15 | No physical schema for a deferred feature. Neighbors are mục 4 names. No new subsystem |
| **D5 Template readiness** | 15 | Sections 1–5 exist. Locale matches the job. A retry has one disposition row per finding |

## Feature draft (`features/<id>/feature_draft.md`)

| Dimension | Weight | What to check |
|-----------|--------|----------------|
| **D1 Traceability** | 20 | The file is that one 4.1 group, is `in_scope`, and the path is `features/<id>/feature_draft.md` for the job's English id. Inner nodes of the group stay in this file. Links point at the module overview |
| **D2 Stack** | 20 | Cites accepted platform rows and module mục 3 by ID and does not copy their Chosen value. A deferred frontend ID is absent. When `api_contract.md` is accepted, success and error shapes cite that file and are not copied. A choice only this feature needs, which both left open, has one rejected option. No contradiction of `platform_decisions.md`, `api_contract.md`, or a module decision |
| **D3 Physical data** | 25 | Columns, keys, and indexes only for tables this feature owns. Each owned table is on the module index. A foreign key to another feature is named on this side |
| **D4 Behavior** | 20 | Flow, interfaces, and failure behavior are specific to this group. A `security_sensitive` feature states the trust boundary. Other features say which feature owns identity |
| **D5 Template readiness** | 15 | Sections 1–6 exist. Locale matches the job. A retry has one disposition row per finding |

## Cross-file checks (module gate)

- Every `in_scope` feature has a `features/<id>/feature_draft.md` in this run, or an untouched `features/<id>/feature.md` when this run did not reopen it
- No `deferred` feature has a new feature draft
- The module table index matches the feature schemas: same table names, same owner, no shared owner
- A foreign key target is a table on the index or an entity of a deferred feature marked as not yet a table

## Verdict mapping

| Condition | Verdict | Writer gate |
|-----------|---------|-------------|
| Module gate PASS, no Critical | PASS | Allowed after user approve, and after S when S is required |
| Module gate PASS, suggestions only | PASS_WITH_NOTES | Allowed after user approve, and after S when S is required |
| Any file below the bar, or any Critical | FAIL | Retry A |

## Critical findings (auto FAIL)

- A 4.1 group that is not in this module, or a group of this module missing from the catalog
- A column list in the module overview, or columns on a deferred entity
- A table with two owners, or an in-scope table missing from the index
- A second value for an accepted platform row, or a second success or error envelope when `api_contract.md` is accepted
- A new subsystem, or a renamed `Mxx`
- The run edits `business_overview.md` or `technical_overview.md`
- A deferred feature given a detail file in this run
- A detail file whose path is not `features/<id>/feature_draft.md` for the job's English id
- A module decision that only one in-scope feature uses
- A feature draft that chooses a different value for a module decision
- A feature mục 5 row that repeats a platform mechanism or a module mục 3 decision
- A `security_sensitive` feature with no trust boundary
- A Critical finding from the previous review with no disposition row
- `scope.features[].id` renamed relative to the job

## Review Report extras (mandatory)

One rubric table per file, then the gate.

```markdown
### Rubric scores — module overview
| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | | 25 | |
| D2 Platform fit | | 20 | |
| D3 Data ownership | | 25 | |
| D4 Scope | | 15 | |
| D5 Template readiness | | 15 | |
| **Overall** | | **100** | |

### Rubric scores — <feature id>
| Dimension | Score (0–max) | Max | Notes |
|-----------|---------------|-----|-------|
| D1 Traceability | | 20 | |
| D2 Stack | | 20 | |
| D3 Physical data | | 25 | |
| D4 Behavior | | 20 | |
| D5 Template readiness | | 15 | |
| **Overall** | | **100** | |

### Module gate
PASS | PASS_WITH_NOTES | FAIL

### Retry routing
- Primary: A
- Rationale: ...
```

Repeat the feature table once per scored feature draft.

This file is the only scoring list. `agents/review-agent.md` sends Module Design reviews here.
