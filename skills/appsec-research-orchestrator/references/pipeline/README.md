# AppSec Research Pipeline (Mr P — Professional)

**User guide**: [`USER-GUIDE.md`](USER-GUIDE.md) — the Mr team, usage scenarios, and how to invoke.

## Goal

When you chat an AppSec topic (for example `HTTP caching`, `OAuth token validation`, `SSRF defense`), the pipeline runs a security team by role and turns the result into **Knowledge Base topic(s)** under `knowledge/`.

**Runtime source of truth**: [`../../SKILL.md`](../../SKILL.md) (cursor-agents: `skills/appsec-research-orchestrator/SKILL.md`). Files in `references/pipeline/` are the design reference.

**Persona names**: [`role-glossary.md`](role-glossary.md)

**Interactive mode**: [`interactive-mode.md`](interactive-mode.md)

## Execution modes

| Mode | Description |
|------|-------------|
| `batch` (default) | Full pipeline in one pass |
| `interactive` | One Mr per turn plus a checkpoint; call Mr QA between steps |
| `qa-only` | Mr QA (Query Assistant) only |
| `single-role` | One pipeline Mr, no final KB |

## Workflow (each subtopic = 1 KB topic)

### 0. Pre-flight (batch / interactive)

1. Search `knowledge/` for duplicates when the target repo has that folder (see the target repo `knowledge/README.md` or [`../knowledge-taxonomy.md`](../knowledge-taxonomy.md))
2. Resolve `category` from the domain taxonomy
3. Emit fenced `SecurityResearchJob` YAML (`## SecurityResearchJob`) per `job-schema.md`
4. Confirm the split plan when `split_confirmation.required` is set or the user asked for a single document

### 1. Role execution (in order)

For each subtopic, write role stubs **before** the final KB:

1. **Mr A (Analyst)** → theory (`#3`, `#4`, minimal `#1–#2`)
2. **Mr S (Strategist)** → threat model, trust boundaries (`#7`, scope)
3. **Mr H (Hazard)** → failure modes (`#8`)
4. **Mr R (Realist)** → assumptions, edge cases (`#7`, `#8`)
5. **Mr B (Builder)** → mitigations and verification (`#7`, `#9`, `#10`)
6. **Mr Q (Qualifier)** → evidence pack (`#11`, `#12`)
7. **Mr W (Writer)** → merge into the final KB, plus reconciliation and quality gates

**Mr QA (Query Assistant)**: interactive only. Q&A at a checkpoint. Not in the chain above.

**Interactive**: one role per turn plus `## Checkpoint` — see [`interactive-mode.md`](interactive-mode.md).

### 2. Final output

- KB topic(s) following the 12-section template
- `proposed_path` per file (default output mode)

## Batch vs interactive

```text
Batch:     Job → [split?] → all stubs → KB
Interactive: Job → [split?] → Mr A → Checkpoint → … → Mr W → Checkpoint → KB
```

## When to split a subtopic

Split when the topic contains several different mechanism axes:

- mechanism semantics, versus trust boundaries and threat scenarios, versus verification and observability signals

## One Concept = One Home (cross-link guideline)

Before creating a new KB topic, check `knowledge/` in the target repo (for example `knowledge/web/HTTP.md`).
When the overlap is significant:

- do not rewrite the core content
- cross-link at `#11 Related Topics`
- state in-scope and out-of-scope in `#1` and/or `#7`
- legacy files: set `legacy_format: true` in `dedup_hits`

## Template prompt

See [`prompt-template.md`](prompt-template.md).
