# SecurityResearchJob Schema (runtime)

## Purpose

This schema turns each research run into a job the pipeline can coordinate. **Emit it** before writing the final KB (except `qa-only` and `single-role`).

Runtime source of truth cho execution: [`../../SKILL.md`](../../SKILL.md) (cursor-agents: `skills/appsec-research-orchestrator/SKILL.md`).

Persona names: [`role-glossary.md`](role-glossary.md).

Interactive protocol: [`interactive-mode.md`](interactive-mode.md).

## Emit contract (mandatory)

1. **When**: After pre-flight (dedup and category resolution), **before** role stubs and the final KB.
2. **Where**: The first fenced YAML block in the response, heading `## SecurityResearchJob`.
3. **Gate**: Do not write `## Role outputs` or the final KB until the job plan has been emitted.
4. **Confirmation**: When `split_confirmation.required` is `true`, stop and ask the user before continuing.
5. **Interactive**: One pipeline role per turn; emit `## Checkpoint` after each role — see [`interactive-mode.md`](interactive-mode.md).

## Execution modes

| `execution_mode` | SecurityResearchJob required? |
|------------------|-------------------------------|
| `batch` (default) | Yes |
| `interactive` | Yes (includes `interactive` state) |
| `qa-only` | No |
| `single-role` | No |

## Job fields

```yaml
job_type: "security_research"
trigger: "chat"

execution_mode: "batch"  # batch | interactive | qa-only | single-role

root_topic: "<topic asked by user>"
category: "<resolved category; e.g. web, application-security>"
difficulty: "<e.g. intermediate>"
status: "draft"
tags: ["<tag1>", "<tag2>"]
prerequisites: "<optional>"
last_updated: "<YYYY-MM-DD>"
output_mode: "propose file path"  # chat-only | propose file path | write to knowledge/

references_requirement:
  - "RFC/standards (priority)"
  - "OWASP"
  - "official/vendor security guidance"

dedup_hits:
  - path: "knowledge/web/HTTP.md"
    overlap: "high|medium|low"
    legacy_format: false  # true if no YAML frontmatter / lifecycle headings
    action: "cross-link|extend|ask-user"

split_confirmation:
  required: false
  reason: "<e.g. user requested single doc but 3 subtopics proposed>"

subtopics:
  - id: "<short-id>"
    subtopic_title: "<KB topic title>"
    proposed_path: "knowledge/web/http-caching-auth.md"
    theory_scope: "<what mechanisms to cover>"
    defensive_scope: "<hardening/monitoring/verification; empty string if N/A>"
    must_include_sections: ["#7", "#8", "#9", "#10"]
    evidence_targets: ["RFC 9111", "OWASP ..."]

evidence_gates:
  rfc_minimum: 2
  rfc_exception_allowed: true
  owasp_minimum: 1
  needs_evidence_cap_percent: 20

reconciliation:
  rule: "Every #10 item must map to #8 or Mr R (Realist) edge case"

# Present when execution_mode: interactive
interactive:
  status: "in_progress"  # in_progress | paused | completed | aborted
  current_subtopic_id: "<short-id>"
  next_role: "A"         # A | S | H | R | B | Q | W
  completed_roles:
    "<short-id>": ["A"]
  invalidated_roles: []
  turn: 1

# Optional: role registry (display names per role-glossary.md)
roles:
  - { id: "P", name: "Professional" }
  - { id: "A", name: "Analyst" }
  - { id: "S", name: "Strategist" }
  - { id: "H", name: "Hazard" }
  - { id: "R", name: "Realist" }
  - { id: "B", name: "Builder" }
  - { id: "Q", name: "Qualifier" }
  - { id: "W", name: "Writer" }
```

## Path resolution

- `proposed_path` = `knowledge/<folder>/<kebab-case>.md`
- `category` frontmatter may use a slash (`networking/http`). The **folder** is always the first segment (`networking/`).
- Example: `category: networking/http` → `knowledge/networking/tcp-overview.md`
- Category taxonomy: target repo `knowledge/README.md` if present; else [`../knowledge-taxonomy.md`](../knowledge-taxonomy.md).

## Section mapping (role -> KB blocks)

Run **in order** Mr A (Analyst) → Mr S (Strategist) → Mr H (Hazard) → Mr R (Realist) → Mr B (Builder) → Mr Q (Qualifier) → Mr W (Writer). Do not run them in parallel.

- Mr A (Analyst): `#3`, `#4` (+ minimal `#1–#2`)
- Mr S (Strategist): `#7` (threat summary + trust boundaries), scope in `#1`/`#7`
- Mr H (Hazard): `#8`
- Mr R (Realist): `#7`, `#8` (assumptions + edge cases)
- Mr B (Builder): `#7`, `#9`, `#10` (controls + verification signals; `#10` maps to `#8`/edge cases)
- Mr Q (Qualifier): `#11`, `#12`
- Mr W (Writer): merge, dedupe, reconciliation, final KB

Mr QA (Query Assistant): interactive-only; not in this chain — see [`interactive-mode.md`](interactive-mode.md).

## `#9` gate

- When `defensive_scope` is **non-empty**, `#9` is required and needs at least 2 verification signals.
- When the job plan is skipped, default `defensive_scope` to non-empty for every AppSec research topic, unless the user asked for pure theory only.

## Subtopic splitting heuristics

Split when these axes show up together and the topic is too broad:

- Mechanism semantics
- Trust boundaries & threat scenarios
- Defensive verification & observability signals

Confirm the split when the user asked for a single document **or** `subtopics.length > 3`.
