# Role output contracts

Constraints per pipeline role. Artifact names: [`artifact-layout.md`](artifact-layout.md).

## O — Host (`business-discovery-orchestrator` / `orchestrator`)

- **Output dir**: `artifacts/business-discovery/` per [`artifacts/README.md`](../../../../artifacts/README.md)
- **Output file (manifest)**: `job.yaml` — full `BusinessDiscoveryJob` per [`job-schema.md`](job-schema.md)
- **Must**: Create `output_dir` on job start; write then update `job.yaml` on every checkpoint
- **Must**: Pass absolute/relative paths from `job.artifacts.*` to delegated agents
- **Resume**: Read existing `artifacts/business-discovery/job.yaml`; reset artifacts only when user starts a new job
- **Must not**: Store pipeline state only in chat (disk is SSoT for resume)

## R — Research (`domain-research-agent`)

- **Input**: User brief, optional retry feedback / `review_report.md`
- **Output file**: `domain_context.md`
- **Must**: Sources table, questions table, glossary (≥3 terms if specialized industry); job `locale` (default `vi`)
- **Must not**: Subsystem table, Out of scope / Future phases / Business rules sections, PASS/FAIL

## B — BA (`ba-agent`)

- **Input**: Brief, full `domain_context.md`, resolved BLOCKING answers
- **Output file**: `business_overview_draft.md`
- **Must**: Sections matching template §D (no 1.4, no 2.4); Hình 1 and Hình 3 are handoff tables; Hình 2 is one business `mindmap`; each 3.x has a Hôm nay | Khi có hệ thống table and a Việc trên hệ thống table; a Part 3 mind map only with three or more groups; job `locale` per §B.2
- **Must not**: Tech stack, API design, unsourced customer facts, or §B.3 sections (Out of scope, Future phases, Business rules)

## V — Review (`review-agent`)

- **Input**: `domain_context.md` + `business_overview_draft.md` + job `quality_gate`
- **Output file**: `review_report.md`
- **Must**: Rubric table per [`rubric.md`](rubric.md), retry routing
- **Artifact type**: `Business Discovery`

## W — Writer (`writer-agent`)

- **Input**: Approved `business_overview_draft.md`, `templates/brd-template.md`, job meta
- **Output file**: `business_overview.md` (fixed name)
- **Must**: Fill §D with §C CSS, §B.1 business pictures, §B.2 locale (default `vi`), §B.3 forbidden sections
- **Must**: Hình 1 and Hình 3 are handoff tables; Hình 2 is one `mindmap`; each subsystem has a Hôm nay | Khi có hệ thống table and a Việc trên hệ thống table; checklist §E. No flowchart or technical foundation tier
- **Must**: Preserve tone; missing numbers use the §B.2 token
- **Gate**: `user_gate.approved_for_writer: true` and review PASS or PASS_WITH_NOTES
- **After write**: delete `business_overview_draft.md` unless user `Keep draft after final`; on **Revise BA**, B recreates draft

## User gates (not a role)

Host uses **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md).

1. **After R**: BLOCKING form before B
2. **After V**: Approve / revise / abort before W