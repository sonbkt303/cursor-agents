# Guide: technical-overview-orchestrator

## When to use it

`business_overview.md` exists (business discovery job `completed`) and you need a technical overview: module codes, one-way dependencies, and a capability diagram per module.

If the business overview does not exist yet, run `@business-discovery-orchestrator` first.

## Templates and artifacts

- Delivery skeleton: [`templates/technical-overview-template.md`](../../../../templates/technical-overview-template.md)
- Base CSS: [`templates/document-style.md`](../../../../templates/document-style.md) §3, plus §C of the technical overview template
- Language comes from the discovery job (`locale`, default Vietnamese)
- Fixed file names, no project subfolder: [`artifact-layout.md`](artifact-layout.md)
- Filled example (Balitex; do not copy that module catalog into another project): [`example/technical-overview.md`](../../../../example/technical-overview.md)

## How to invoke

```text
@technical-overview-orchestrator
Use technical-overview-orchestrator.
Execution mode: interactive
Source: artifacts/01-business-discovery/business_overview.md
Output dir: artifacts/02-technical-overview
```

To write mục 6 (prototype, routes, models), add `Repo: <path>`. With no `Repo` line, the delivery has no mục 6.

Or `@orchestrator` + `Pipeline: TechnicalOverview`.

## Draft and delivery

- **`technical_overview_draft.md`**: markdown and mermaid for review. Do not send it out.
- **`technical_overview.md`**: styled delivery, after review passes and you approve.
- After the delivery is written, the skill **deletes the draft** unless you say `Keep draft after final`.
- **`decisions.md`**: module codes, dependency edges, and rejected options. Kept when the business overview changes.

## Output

```text
artifacts/02-technical-overview/
  job.yaml
  technical_overview_draft.md
  review_report.md
  decisions.md
  technical_overview.md
```

## Resume

```text
@technical-overview-orchestrator
Use technical-overview-orchestrator.
Output dir: artifacts/02-technical-overview
Resume from job.yaml.
```

The skill recomputes the SHA-256 of the business overview. If the hash changed, it rewrites only modules whose mục 2.2 / 3.x changed, then scores the whole draft again.

## Flow

AskQuestion — [`user-question-pack.md`](user-question-pack.md).

1. Ask the open assumptions (sites, login, approval depth, data scope) if they are not answered yet.
2. Agent P writes the draft.
3. Agent V scores it. Below 75, or any dimension below 60: P revises, at most 2 consecutive FAILs.
4. At the threshold: you approve, send feedback, or stop.
5. Feedback sends P back to revise and V to score again before you see the next draft.
6. Feedback that changes the module list stops the job and returns to business discovery.
7. When you approve, Writer writes `technical_overview.md`.

## Roles

| Role | Output |
|------|--------|
| P | `technical_overview_draft.md` |
| V | `review_report.md` |
| W | `technical_overview.md` |

## Next step

This skill is step 2 of 3. It runs only after business discovery is `completed`. When `technical_overview.md` is `completed`, the next step is `@module-design-orchestrator` (one module per job). The skill names that step and stops. It does not start it.

Guide: [`skills/module-design-orchestrator/references/pipeline/USER-GUIDE.md`](../../../module-design-orchestrator/references/pipeline/USER-GUIDE.md).

## Setup

`scripts/setup.ps1` or `setup.sh` (run once more so the new skill is symlinked).
