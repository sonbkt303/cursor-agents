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

## Place in the design flow

Step 1 of 3. The design flow is business discovery, then technical overview, then module design. Each step is its own skill and its own job.

On `status: completed`, name `@technical-overview-orchestrator` as the next step and stop. Do not start it.

## How to invoke

Because `disable-model-invocation: true`, invoke explicitly:

1. `@business-discovery-orchestrator` in Cursor chat, or  
2. First line: `Use business-discovery-orchestrator.`

User guide: [`references/pipeline/USER-GUIDE.md`](references/pipeline/USER-GUIDE.md). Prompts: [`references/pipeline/prompt-template.md`](references/pipeline/prompt-template.md).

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
- `docs/agent-role-boundary.md` — specialty stays in the agent; this skill's template and role-output-contract own the document shape
- `templates/brd-template.md` — business overview document shape

## Response structure

### Interactive

1. **`## BusinessDiscoveryJob`** — YAML per `job-schema.md`; **write** `job.yaml` to `output_dir` immediately
2. Role steps — write role artifacts under `output_dir` per `artifact-layout.md`
3. **`## Checkpoint`** after every step — **update** `job.yaml` on disk (see `job-schema.md` disk sync)
4. At user gates: **`AskQuestion`** per `user-question-pack.md`
5. After V: wait for **Approve and write the business overview** unless `require_user_approve` is false
6. W: write **`business_overview.md`** in job `locale` (default `vi`, §B.2) using §C CSS + §D. **§B.1:** Hình 1 and Hình 3 are handoff tables; Hình 2 is one business mind map; each subsystem has a Hôm nay | Khi có hệ thống table, and a mind map only when that area has three or more work groups. No flowchart, subgraph, or technical foundation tier. No Out of scope, Future phases, or Business rules (§B.3)
7. On **completed**: delete **`business_overview_draft.md`** unless user asked to keep — regenerate draft only on **Revise BA** or new review cycle (see `artifact-layout.md`). Name `@technical-overview-orchestrator` and stop

### Batch

Emit paths per `artifact-layout.md`; final file = `business_overview.md` only when approved.

## Customer diagrams

Pure business pictures for leadership. Full rules: `templates/brd-template.md` §B.1 and §D.1. Two types only:

- **Mind map** (Mermaid `mindmap` only) answers what the work consists of. Use it for Hình 2, and inside one Part 3 card when that area has three or more groups. One center, three or four branches. Each leaf is a job or a rule, about six words, written in the job locale. The center is a business agreement or a work area. When `locale` is `vi`, a company-wide rules area is centered **Quy tắc chung của công ty**. Do not center the map on Nền tảng, Platform, or Module. Do not label leaves as login accounts, data scope, or audit logs. Write the work, for example: each person has their own identity; who may see which plant's numbers; who approved and who edited.
- **Table** answers who the work passes through. Hình 1 columns: step, who, tool, consequence. Hình 3 columns: order, department, handoff. When `locale` is `vi` the section title is **Một việc đi từ đầu đến báo cáo**. Each subsystem has a **Today | With the system** table (`Hôm nay | Khi có hệ thống` when `locale` is `vi`).

Do not draw a technical tier under the work areas (permissions engine, workflow, integration). `document-style.md` Mermaid rules (flowchart, `subgraph`, `classDef`, ER, foreign-key arrows) do not apply to this pipeline.

## Role workflow

1. **R** → `domain_context.md`
2. **User** — BLOCKING (AskQuestion)
3. **B** → `business_overview_draft.md`
4. **V** → `review_report.md` (artifact type **Business Discovery**)
5. **User** — approve / revise
6. **W** → `business_overview.md`

## Artifact layout

Repo: [`artifacts/README.md`](../../artifacts/README.md). Pipeline SSoT: [`references/pipeline/artifact-layout.md`](references/pipeline/artifact-layout.md) — `output_dir` = **`artifacts/01-business-discovery`** (fixed filenames; no subfolders).

**Job id** (manifest field only): kebab-case from `project_name` if user omits (e.g. `balitex-garment-erp`).

**Resume:** `Output dir: artifacts/01-business-discovery` — read `job.yaml` first.

## Orchestrator integration

When `orchestrator` runs `BusinessDiscovery`, emit Pipeline Status, pass full artifacts, map review FAIL → retry routing.

## Example first line

```text
Use business-discovery-orchestrator.
Execution mode: interactive
Project name: Balitex Garment ERP
Industry: Garment / manufacturing
Brief: The customer needs a garment ERP. Today they run the work in Excel and Zalo...
Output dir: artifacts/01-business-discovery
```