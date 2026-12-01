---
name: technical-overview-orchestrator
description: >-
  Technical overview after an approved business overview. Coordinates
  solution-decomposition-agent, review-agent (rubric), and writer-agent to
  produce technical_overview.md. Business overview is the source of truth for
  scope. Default interactive mode with score threshold and user approval
  before final write. Flat output folder artifacts/02-technical-overview/.
disable-model-invocation: true
---

# Technical Overview Orchestrator

## What this skill does

Turn a **completed** `business_overview.md` into a reviewed technical overview: module codes, dependency direction, and a capability diagram per subsystem. Brief copy: `templates/technical-overview-template.md` §A.

Pipeline: **[user] → P → V → [user] → W**

Do **not** call `architecture-agent` or `adversarial-critic`. Do **not** invent subsystems that mục 2.2 does not list.

## Place in the design flow

Step 2 of 3. Run only after business discovery is `completed`. On `status: completed`, name `@module-design-orchestrator` as the next step and stop. Do not start it. One module is one later job.

## How to invoke

Because `disable-model-invocation: true`, invoke explicitly:

1. `@technical-overview-orchestrator` in Cursor chat, or
2. First line: `Use technical-overview-orchestrator.`

User guide: [`references/pipeline/USER-GUIDE.md`](references/pipeline/USER-GUIDE.md). Prompts: [`references/pipeline/prompt-template.md`](references/pipeline/prompt-template.md).

Alternatively: `@orchestrator` with `Pipeline: TechnicalOverview`.

## Skill routing

| Mode | When |
|------|------|
| `interactive` (**default**) | BLOCKING assumptions, review gate, user approves before Writer |
| `batch` | P then V in one response; still stop before W if BLOCKING or `require_user_approve` |
| `single-role` | One of P / V only |

## Canonical references

- `references/pipeline/job-schema.md` — `TechnicalOverviewJob`
- `references/pipeline/artifact-layout.md` — fixed filenames, flat folder
- `references/pipeline/role-glossary.md` — P, V, W
- `references/pipeline/role-output-contract.md` — per-role I/O
- `references/pipeline/interactive-mode.md` — checkpoints (SSoT)
- `references/pipeline/user-question-pack.md` — AskQuestion (SSoT)
- `references/pipeline/rubric.md` — review scoring
- `agents/solution-decomposition-agent.md`, `agents/review-agent.md`, `agents/writer-agent.md`
- `docs/agent-role-boundary.md` — specialty stays in the agent; this skill's template and role-output-contract own the document shape
- `templates/technical-overview-template.md` — final document shape

## Preconditions (stop if any fail)

1. `artifacts/01-business-discovery/business_overview.md` exists.
2. `artifacts/01-business-discovery/job.yaml` exists and `status: completed`.
3. The overview has mục **2.2** (subsystem table) and one **3.x** block per 2.2 row.
4. If `artifacts/02-technical-overview/job.yaml` exists and `project_name` differs, **AskQuestion** archive-or-overwrite before writing. Archiving is the user's copy of the folder aside. This skill does not create a project subfolder.

## Response structure

### Interactive

1. Read the business discovery job. Copy `locale` (default `vi`) and `project_name`.
2. Compute SHA-256 of `business_overview.md` (`sha256sum` or `Get-FileHash -Algorithm SHA256`). Store `source.content_hash` and `source.module_index` (one entry per mục 2.2 row: `id`, `name`).
3. **`## TechnicalOverviewJob`** — YAML per `job-schema.md`. **Write** `job.yaml` immediately.
4. If hash differs from the previous job, set `status: stale` and `stale.changed_sections` from the module-index diff. Keep `decisions.md`.
5. At the assumption gate: **`AskQuestion`** per `user-question-pack.md` unless `blocking_questions.resolved` is already true.
6. **P** → `technical_overview_draft.md`. On stale, rewrite only changed or added subsystems; keep codes from `decisions.md`.
7. **V** → `review_report.md` (artifact type **Technical Overview**).
8. **`## Checkpoint`** after every step — **update** `job.yaml` (see `job-schema.md`).
9. Below threshold or any Critical: retry P with Re-review Criteria verbatim, max `retry.max_per_role` (2). Then escalate. User feedback resets `retry.decomposition` to 0.
10. At or above threshold: wait for **Approve and write the technical overview** unless `require_user_approve` is false.
11. User feedback that adds, removes, or renames a subsystem, or contradicts the business overview: do **not** edit the draft. Stop and send the user back to business discovery.
12. **W** writes **`technical_overview.md`** only when review is PASS or PASS_WITH_NOTES (or `override_threshold`) and `user_gate.approved_for_writer: true`.
13. On **completed**: delete **`technical_overview_draft.md`** unless the user asked to keep it. Name `@module-design-orchestrator` and stop.

### Batch

Same gates. Emit paths per `artifact-layout.md`. Final file = `technical_overview.md` only when approved.

## Source of truth

| Content | Owner | Other docs |
|---------|--------|------------|
| Goals, process, roles, pain, mục 2.2 list, mục 3.x work | `business_overview.md` | Link. Do not copy paragraphs. Do not add or drop a subsystem |
| Module code `Mxx`, slug, block, boundary, dependencies, capability groups | This overview | Assign codes here. Reuse codes from `decisions.md` |
| Customer facts | Business overview + resolved BLOCKING answers | Industry patterns are assumptions, marked not decided (`chưa chốt` when `locale` is `vi`) |
| Prototype counts, routes, schema | Repository at `source.repo_path` | Omit mục 6 when `repo_path` is empty. Never invent counts |

Conflict order: business overview (business) over this overview (technical). A lower document that disagrees is the one that changes.

## Diagrams

This pipeline uses Mermaid `flowchart` and `subgraph` per `templates/document-style.md` §5 and `templates/technical-overview-template.md` §B. Business-discovery mind-map rules do not apply. Diagrams show subsystem **names**. Codes stay in tables and headings.

## Artifact layout

Repo: [`artifacts/README.md`](../../artifacts/README.md). Pipeline SSoT: [`references/pipeline/artifact-layout.md`](references/pipeline/artifact-layout.md).

`output_dir` = **`artifacts/02-technical-overview`** (fixed filenames; no project subfolder).

**Resume:** `Output dir: artifacts/02-technical-overview` — read `job.yaml` first. Recompute the business-overview hash. If it changed, `status: stale` before P.

## Orchestrator integration

When `orchestrator` runs `TechnicalOverview`, emit Pipeline Status, pass artifact **paths** (do not paste the styled overview), map review FAIL → retry P.

## Example first line

```text
Use technical-overview-orchestrator.
Execution mode: interactive
Source: artifacts/01-business-discovery/business_overview.md
Output dir: artifacts/02-technical-overview
Repo: <optional path; omit to skip mục 6>
```
