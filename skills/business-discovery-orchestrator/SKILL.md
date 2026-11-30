---
name: business-discovery-orchestrator
description: >-
  Business discovery for customer software requests. Coordinates
  domain-research-agent, ba-agent, review-agent (rubric), and writer-agent
  to produce business_overview.md per templates/brd-template.md. Default
  interactive mode with score threshold and user approval before final write.
disable-model-invocation: true
---

# Business Discovery Orchestrator

## What this skill does

Turn a **vague customer software request** into reviewed business analysis and a **customer-facing business overview** using `templates/brd-template.md`. Brief copy: `templates/brd-template.md` §A.

Pipeline: **R → [user] → B → V → [user] → W**

## How to invoke

Because `disable-model-invocation: true`, invoke explicitly:

1. `@business-discovery-orchestrator` in Cursor chat, or  
2. First line: `Use business-discovery-orchestrator.`

User guide (Vietnamese): [`references/pipeline/USER-GUIDE.md`](references/pipeline/USER-GUIDE.md). Prompts: [`references/pipeline/prompt-template.md`](references/pipeline/prompt-template.md).

Alternatively: `@orchestrator` with `Pipeline: BusinessDiscovery`.

## Skill routing

| Mode | When |
|------|------|
| `interactive` (**default**) | Review each role; BLOCKING Q&A; user approves before Writer |
| `batch` | All roles in one response; still stop before W if BLOCKING or `require_user_approve` |
| `single-role` | One of R / B only — no job required for quick slice |

## Canonical references

- `references/pipeline/job-schema.md` — `BusinessDiscoveryJob`
- `references/pipeline/artifact-layout.md` — fixed artifact filenames
- `references/pipeline/role-glossary.md` — R, B, V, W
- `references/pipeline/role-output-contract.md` — per-role I/O
- `references/pipeline/interactive-mode.md` — checkpoints (SSoT)
- `references/pipeline/user-question-pack.md` — AskQuestion / selectable options (SSoT)
- `references/pipeline/rubric.md` — review scoring
- `agents/domain-research-agent.md`, `agents/ba-agent.md`, `agents/review-agent.md`, `agents/writer-agent.md`
- `templates/brd-template.md` — business overview document shape

## Response structure

### Interactive

1. **`## BusinessDiscoveryJob`** — YAML per `job-schema.md`; **write** `job.yaml` to `output_dir` immediately
2. Role steps — write role artifacts under `output_dir` per `artifact-layout.md`
3. **`## Checkpoint`** after every step — **update** `job.yaml` on disk (see `job-schema.md` disk sync)
4. At user gates: **`AskQuestion`** per `user-question-pack.md`
5. After V: wait for **Chốt và viết business overview** unless `require_user_approve` is false
6. W: write **`business_overview.md`** (§C CSS + §D skeleton, **§B.1 visual-first** — Mermaid + bảng, ít văn bản)
7. On **completed**: delete **`business_overview_draft.md`** unless user asked to keep — regenerate draft only on **Revise BA** or new review cycle (see `artifact-layout.md`)

### Batch

Emit paths per `artifact-layout.md`; final file = `business_overview.md` only when approved.

## Role workflow

1. **R** → `domain_context.md`
2. **User** — BLOCKING (AskQuestion)
3. **B** → `business_overview_draft.md`
4. **V** → `review_report.md` (artifact type **Business Discovery**)
5. **User** — approve / revise
6. **W** → `business_overview.md`

## Artifact layout

Repo: [`artifacts/README.md`](../../artifacts/README.md). Pipeline SSoT: [`references/pipeline/artifact-layout.md`](references/pipeline/artifact-layout.md) — `output_dir` = **`artifacts/business-discovery`** (fixed filenames; no subfolders).

**Job id** (manifest field only): kebab-case from `project_name` if user omits (e.g. `balitex-garment-erp`).

**Resume:** `Output dir: artifacts/business-discovery` — read `job.yaml` first.

## Orchestrator integration

When `orchestrator` runs `BusinessDiscovery`, emit Pipeline Status, pass full artifacts, map review FAIL → retry routing.

## Example first line

```text
Use business-discovery-orchestrator.
Execution mode: interactive
Project name: Balitex Garment ERP
Industry: Garment / manufacturing
Brief: Khách cần ERP may mặc, hiện quản lý bằng Excel và Zalo...
Output dir: artifacts/business-discovery
```