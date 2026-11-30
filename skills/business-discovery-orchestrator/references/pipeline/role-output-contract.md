# Role output contracts

Constraints per pipeline role. Artifact names: [`artifact-layout.md`](artifact-layout.md).

## O — Host (`business-discovery-orchestrator` / `orchestrator`)

- **Output dir**: `artifacts/business-discovery/<job_id>/` per [`artifacts/README.md`](../../../../artifacts/README.md)
- **Output file (manifest)**: `job.yaml` — full `BusinessDiscoveryJob` per [`job-schema.md`](job-schema.md)
- **Must**: Create `output_dir` on job start; write then update `job.yaml` on every checkpoint
- **Must**: Pass absolute/relative paths from `job.artifacts.*` to delegated agents
- **Resume**: Read existing `job.yaml`; do not re-emit a new `job_id` unless user starts a new job
- **Must not**: Store pipeline state only in chat (disk is SSoT for resume)

## R — Research (`domain-research-agent`)

- **Input**: User brief, optional retry feedback / `review_report.md`
- **Output file**: `domain_context.md`
- **Must**: Sources table, questions table, glossary (≥3 terms if specialized industry)
- **Must not**: Subsystem table, phased delivery plan, PASS/FAIL

## B — BA (`ba-agent`)

- **Input**: Brief, full `domain_context.md`, resolved BLOCKING answers
- **Output file**: `business_overview_draft.md`
- **Must**: Sections matching template Phần 1–5 (draft quality OK)
- **Must not**: Tech stack, API design, new unsourced customer facts

## V — Review (`review-agent`)

- **Input**: `domain_context.md` + `business_overview_draft.md` + job `quality_gate`
- **Output file**: `review_report.md`
- **Must**: Rubric table per [`rubric.md`](rubric.md), retry routing
- **Artifact type**: `Business Discovery`

## W — Writer (`writer-agent`)

- **Input**: Approved `business_overview_draft.md`, `templates/brd-template.md`, job meta
- **Output file**: `business_overview.md` (fixed name)
- **Must**: Fill customer-facing template with §C CSS; preserve tone; mark `[cần xác nhận]`
- **Gate**: `user_gate.approved_for_writer: true` and review PASS or PASS_WITH_NOTES
- **After write**: delete `business_overview_draft.md` unless user `Keep draft after final`; on **Revise BA**, B recreates draft

## User gates (not a role)

Host uses **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md).

1. **After R**: BLOCKING form before B
2. **After V**: Approve / revise / abort before W