# TechnicalOverviewJob Schema

Runtime source of truth: [`../../SKILL.md`](../../SKILL.md).

Artifacts: [`artifact-layout.md`](artifact-layout.md). Interactive protocol: [`interactive-mode.md`](interactive-mode.md).

## Emit contract

1. **When**: First block after the precondition check, except `single-role`.
2. **Where (chat)**: Fenced YAML under heading `## TechnicalOverviewJob`.
3. **Where (disk)**: Same YAML at `artifacts.job` (`job.yaml`). Create `output_dir` if needed.
4. **Gate**: No draft body in chat until the job is emitted and BLOCKING answers are resolved (or there were none).

## Disk sync contract

After **every** `## Checkpoint`, rewrite `job.yaml` (full job, not a one-field patch).

| Event | Minimum update |
|-------|----------------|
| Job created | Full job + `artifacts.*` + `source.content_hash` + `source.module_index` |
| Hash mismatch | `status: stale`, `stale.changed_sections`, `stale.is_stale: true` |
| User BLOCKING | `blocking_questions`, `status` (`blocked` ↔ `draft` or `stale`) |
| P done | `interactive.*` |
| V done | `review.*`, `interactive.next_role` → `user_review` |
| User gate | `user_gate.*`, `status` → `approved_for_write` when writer is approved |
| User feedback | `user_gate.feedback`, `retry.decomposition: 0`, `status: draft` |
| W done | `status: completed`, `interactive.next_role: done` |
| Retry / abort | `retry.*`, `status` |

**Resume:** Read `artifacts/02-technical-overview/job.yaml`. Recompute the business-overview hash. Do not reset the manifest unless the user starts a new job.

**New project:** Different `project_name` → AskQuestion (archive or overwrite) before replacing files. No `<project-slug>` directory.

## Fields

```yaml
job_type: technical_overview
job_id: "<kebab-case-or-uuid>"  # manifest only — not a directory name
trigger: chat

execution_mode: interactive  # interactive | batch | single-role

customer_name: "<from business discovery job>"
project_name: "<from business discovery job>"
locale: vi  # copied from business discovery; vi | en

status: draft  # draft | blocked | stale | approved_for_write | completed | aborted

output_dir: "artifacts/02-technical-overview"
template_path: "templates/technical-overview-template.md"

source:
  business_overview: "artifacts/01-business-discovery/business_overview.md"
  business_job: "artifacts/01-business-discovery/job.yaml"
  content_hash: "<sha256 hex>"
  module_index: []  # { id: "2.2-1", name: "<subsystem name>" }
  repo_path: ""  # empty → do not write mục 6

quality_gate:
  score_threshold: 75
  min_dimension_score: 60
  require_user_approve: true

artifacts:
  job: "artifacts/02-technical-overview/job.yaml"
  technical_overview_draft: "artifacts/02-technical-overview/technical_overview_draft.md"
  review_report: "artifacts/02-technical-overview/review_report.md"
  decisions: "artifacts/02-technical-overview/decisions.md"
  technical_overview: "artifacts/02-technical-overview/technical_overview.md"

blocking_questions:
  count: 0
  resolved: false
  answers: []

stale:
  is_stale: false
  changed_sections: []  # module_index ids added, removed, or renamed

review:
  overall_score: null
  verdict: null  # PASS | PASS_WITH_NOTES | FAIL
  dimension_scores: {}

user_gate:
  approved_for_writer: false
  override_threshold: false
  feedback: ""

retry:
  decomposition: 0  # consecutive review FAILs; user feedback resets to 0
  max_per_role: 2

interactive:
  next_role: user_blocking  # user_blocking | P | V | user_review | W | done
  completed_roles: []
```

## Status transitions

```text
draft → blocked (unresolved BLOCKING before P)
blocked → draft (user answered)
draft → stale (business overview hash changed)
stale → draft (P started on the delta)
draft → approved_for_write (V PASS/notes + score + user approve)
approved_for_write → completed (technical_overview.md delivered)
* → aborted
```

## decisions.md

Append-only. P and W read it on every turn. Rows survive a stale rewrite.

```markdown
# Accepted decisions

| ID | Type | Statement | Source | Date |
|----|------|-----------|--------|------|
| D-1 | module-code | 2.2 «…» = M01 `slug` | first draft / user | YYYY-MM-DD |
| D-2 | dependency | M05 depends on M01 | user / draft | YYYY-MM-DD |
| D-3 | rejected | SSO | Q-auth | YYYY-MM-DD |
```

Types: `module-code`, `dependency`, `rejected`, `assumption`. Changing a row requires a user gate. P must not renumber an existing `module-code`.
