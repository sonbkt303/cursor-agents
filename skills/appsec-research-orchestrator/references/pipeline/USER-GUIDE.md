# Guide: appsec-research-orchestrator

This guide is for someone who wants to research an Application Security topic and receive **Knowledge Base topic(s)** under `knowledge/`.

- **Runtime (agent)**: [`../../SKILL.md`](../../SKILL.md) (cursor-agents: `skills/appsec-research-orchestrator/SKILL.md`)
- **Persona names (SSoT)**: [`role-glossary.md`](role-glossary.md)
- **Copy-paste prompts (SSoT)**: [`prompt-template.md`](prompt-template.md)

---

## 1. What this skill is

`appsec-research-orchestrator` is coordinated by **Mr P (Professional)**. Mr P does not write the KB directly. He runs a security team (Mr A through Mr W). Each member covers one angle, then the pieces are merged into a KB topic that follows the 12-section template.

**Use the orchestrator when:**

- You want an AppSec topic researched (for example `HTTP caching`, `JWT validation`, `SSRF prevention`) and you need structured output: evidence, a threat model, failure modes, and mitigations.
- You want a duplicate check against `knowledge/` before a new topic is written (One Concept = One Home).

**Use `kb-write-topic` instead when:**

- You already have the content and only need one KB topic formatted quickly, with no multi-role pipeline.

| Skill / mode | When |
|--------------|------|
| `appsec-research-orchestrator` + `batch` | A full KB in one pass |
| `appsec-research-orchestrator` + `interactive` | Review each Mr, and ask or edit between steps |
| `appsec-research-orchestrator` + `qa-only` | A short question through Mr QA |
| `appsec-research-orchestrator` + `single-role` | One angle only (threat, failure mode, evidence, …) |
| `kb-write-topic` | Format one KB topic quickly, without the team |

---

## 2. How to invoke

The skill has `disable-model-invocation: true`. You must **invoke it explicitly**. It does not start on its own.

**Option 1:** Type `@appsec-research-orchestrator` in Cursor chat.

**Option 2:** First line of the prompt:

```text
Use appsec-research-orchestrator (Mr P — Professional).
```

Add `Execution mode:` when you do not want batch (the default is `batch`).

### Required fields (batch / interactive)

| Field | Example |
|-------|---------|
| Research Topic | `SSRF prevention in microservices` |
| Category | `application-security` |
| Difficulty | `beginner` / `intermediate` / `advanced` |
| Tags | `ssrf, microservices, egress` |
| Status | `draft` |
| Last updated | `2026-07-17` |
| References requirement | `RFC/standards first, then OWASP` |

If pre-flight finds an overlapping topic in `knowledge/`, add `Related` or let Mr P record it in the job plan.

---

## 3. Four execution modes

| Mode | When | Main output |
|------|------|-------------|
| `batch` (default) | You want a full KB in one pass | `SecurityResearchJob` → role stubs → KB topic(s) |
| `interactive` | You want to review each Mr and edit before the next step | One Mr per turn + `## Checkpoint` |
| `qa-only` | A short concept question, no KB | `## Mr QA (Query Assistant)` |
| `single-role` | One specific angle | One `### Mr X (...)` stub, no final KB |

Interactive protocol: [`interactive-mode.md`](interactive-mode.md).

```text
Batch:       Job → [split?] → all stubs → KB
Interactive: Job → [split?] → Mr A → Checkpoint → … → Mr W → KB
Qa-only:     Mr QA answer
Single-role: One Mr stub
```

---

## 4. The team — members, function, task

**Mnemonic chain**: Professional → Analyst → Strategist → Hazard → Realist → Builder → Qualifier → Writer (P → A → S → H → R → B → Q → W).

| Member | Function | Main task | KB sections |
|--------|----------|-----------|-------------|
| **Mr P (Professional)** | Coordinate | Pre-flight, dedup `knowledge/`, job plan, run the team | — |
| **Mr A (Analyst)** | Theory | How the mechanism works, terminology; no controls in the theory section | `#3`, `#4`, at least `#1–#2` |
| **Mr S (Strategist)** | Security architecture | Threat model, trust boundaries, attack surface, in/out of scope | `#7`, `#1` |
| **Mr H (Hazard)** | Risk / failure | Failure modes and common mistakes — **defensive framing**, no exploit walkthrough | `#8` |
| **Mr R (Realist)** | Challenge | Assumptions and edge cases — where a defense can fail | `#7`, `#8` |
| **Mr B (Builder)** | Defense | Mitigations, best practices, verification signals | `#7`, `#9`, `#10` |
| **Mr Q (Qualifier)** | Evidence library | Evidence pack, related links, qualify claims | `#11`, `#12` |
| **Mr W (Writer)** | Edit | Merge stubs into the final KB, dedupe, reconciliation, quality gates | `#1–#12` |
| **Mr QA (Query Assistant)** | Q&A | Explain a stub or a term, and suggest `Proceed` / `Amend` | — (interactive only) |

### Pipeline order (required)

```text
Mr A (Analyst) → Mr S (Strategist) → Mr H (Hazard) → Mr R (Realist) → Mr B (Builder) → Mr Q (Qualifier) → Mr W (Writer)
```

**Mr QA** is not in that chain. Call him on demand at a checkpoint, or through `qa-only`.

Mr H runs **before** Mr B so each `#10` item (mitigation) can map back to `#8` (failure mode) or to an edge case from Mr R.

Full table and naming rules: [`role-glossary.md`](role-glossary.md).

---

## 5. Scenarios

Each scenario: **Goal** → **Prompt** (copy-paste) → **Expect** → **Next step**.

Full prompts: [`prompt-template.md`](prompt-template.md).

---

### Scenario 1 — Research a new topic and get the KB in one pass

**Goal:** A new topic. You trust the pipeline and want a full KB in one response.

**Prompt:**

```text
Use appsec-research-orchestrator (Mr P — Professional).
Execution mode: batch.

Research Topic: HTTP cache key and Vary header correctness.
Category: web. Difficulty: intermediate. Tags: http, caching, vary.
Status: draft. Last updated: 2026-07-17.
References requirement: RFC/standards first, then OWASP.
Theory-first (70/30), but defensive must include hardening + monitoring + verification (proof signals in #9).
Check knowledge/ for duplicates before writing.
Output: SecurityResearchJob YAML first, then role stubs, then KB topic(s) (#1–#12). Output mode: propose file path.
```

**Expect:** `## SecurityResearchJob` → `## Role outputs (internal)` (every Mr) → `## KB topic(s)` with `**Proposed path**:`.

**Next step:** Review the KB, edit by hand, or use `write to knowledge/` when you want the file written.

---

### Scenario 2 — A broad topic that needs a split confirmed first

**Goal:** The topic spans several mechanism axes. You want Mr P to propose a split and you approve it before roles run.

**Prompt:** Same as batch, plus:

```text
If too broad, split into subtopics (atomic documents) and confirm split plan first.
```

**Expect:** Job YAML has `split_confirmation.required: true`. The agent **stops** after the job plan and does not emit stubs or a KB yet.

**Next step:** Reply with one of:

```text
Approve split plan: all 3 subtopics. Proceed.
```

```text
Merge to 1 doc: <title>. Proceed.
```

---

### Scenario 3 — Review each Mr and edit between steps

**Goal:** Control each step. Do not take a full dump at once.

**Prompt:**

```text
Use appsec-research-orchestrator (Mr P — Professional).
Execution mode: interactive.

Research Topic: SSRF prevention in microservices.
Category: application-security. Difficulty: intermediate.
Tags: ssrf, microservices, egress.
Status: draft. Last updated: 2026-07-17.
References requirement: RFC/standards first, then OWASP.
Output mode: propose file path.
```

**Expect:** Turn 1 = job YAML + Mr A stub + `## Checkpoint`. Each later turn = at most one Mr + a Checkpoint.

**Next step:** Reply `Proceed` to run the next Mr.

---

### Scenario 4 — Ask Mr QA at a checkpoint

**Goal:** Clarify the stub just emitted, or a term, before continuing.

**Prompt:** (during interactive, after a Checkpoint)

```text
Ask Mr QA: What is the difference between egress filtering and SSRF allowlists?
```

**Expect:** `## Mr QA (Query Assistant)` + Checkpoint. The **Next** role does not change.

**Next step:** `Proceed`, or `Amend Mr X: ...` if the stub needs a change.

---

### Scenario 5 — Amend a stub that was already emitted

**Goal:** Change one Mr's output and invalidate the downstream Mrs for that subtopic.

**Prompt:**

```text
Amend Mr H: Add failure mode for DNS rebinding in internal metadata access.
```

**Expect:** The Mr H stub is emitted again. Stubs after H (R, B, Q, W) are invalidated for that subtopic.

**Next step:** `Proceed` to rerun from Mr R (or the next role in the job state).

---

### Scenario 6 — Stop and resume later

**Goal:** Pause mid-session and continue later.

**Stop:**

```text
Abort
```

**Resume (new session):**

```text
Resume interactive
[paste or reference the SecurityResearchJob YAML from the previous turn]
Proceed
```

**Expect:** The agent re-emits the job YAML with the `interactive` state updated and continues from `next_role`.

Stubs that are no longer in context are not valid. Paste them again or rerun from the missing role. Detail: [`interactive-mode.md`](interactive-mode.md).

---

### Scenario 7 — A short concept question, no KB

**Goal:** One AppSec question, with no pipeline and no KB.

**Prompt:**

```text
Use appsec-research-orchestrator (Mr P — Professional).
Execution mode: qa-only.

Topic: HTTP cache poisoning.
Ask Mr QA: When should I use Vary: Cookie vs marking responses private?
```

**Expect:** Only `## Mr QA (Query Assistant)`. No job YAML, no stubs, no KB.

---

### Scenario 8 — Failure modes only

**Goal:** The Hazard angle, without the full pipeline.

**Prompt:**

```text
Use appsec-research-orchestrator (Mr P — Professional).
Execution mode: single-role.

Role: Mr H (Hazard).
Topic: JWT alg confusion.
Question: List common failure modes (defensive framing only).
```

**Expect:** `## Role outputs (internal)` with one heading `### Mr H (Hazard)`.

**Other roles:** `Mr A (Analyst)`, `Mr S (Strategist)`, `Mr R (Realist)`, `Mr B (Builder)`, `Mr Q (Qualifier)`.

---

### Scenario 9 — Evidence pack only

**Goal:** Collect references and qualify claims for one topic.

**Prompt:**

```text
Use appsec-research-orchestrator (Mr P — Professional).
Execution mode: single-role.

Role: Mr Q (Qualifier).
Topic: OAuth 2.0 PKCE for public clients.
Question: List RFC/standards and OWASP references for PKCE claims; flag anything that needs evidence.
```

**Expect:** An Mr Q stub with evidence-oriented bullets, and no final KB.

---

### Scenario 10 — Orchestrator or kb-write-topic

| Situation | Choose |
|-----------|--------|
| New topic that needs threat, failure modes, mitigations, and evidence | `appsec-research-orchestrator` batch |
| Review or edit each step | `interactive` |
| One short question | `qa-only` |
| Threat model or failure modes only | `single-role` |
| You already have an outline and only need KB format | `kb-write-topic` |

---

## 6. Reply commands in interactive mode

After each Checkpoint, reply with **one** of these:

| Command | Behavior |
|---------|----------|
| `Proceed` | Run the next Mr |
| `Ask Mr QA: <question>` | Mr QA answers; the pipeline does not advance |
| `Amend Mr X: <change>` | Revise Mr X's stub; invalidate downstream |
| `Skip to Mr W` | Merge the stubs already on hand (warning: the pipeline is not complete) |
| `Abort` | Stop; keep job state so you can resume |

Split confirmation: `Approve split plan: ...` / `Merge to 1 doc: ...` — see [`interactive-mode.md`](interactive-mode.md).

Example interactive turn: [`../example-interactive-turn.md`](../example-interactive-turn.md).

---

## 7. Output and quality

### Output modes (how the file is delivered)

| Mode | Propose a path | Write the file |
|------|----------------|----------------|
| `propose file path` (default) | Yes (`**Proposed path**:`) | No |
| `chat-only` | No | No |
| `write to knowledge/` | Yes | Yes (do not overwrite without confirmation) |

Path: `knowledge/<folder>/<kebab-case>.md`. The folder is the first segment of `category`.

Category taxonomy: prefer `knowledge/README.md` in the target repo; otherwise [`../knowledge-taxonomy.md`](../knowledge-taxonomy.md).

### Quality gates (summary)

- **One Concept = One Home** — dedup `knowledge/` before writing; cross-link `#11`; do not copy core content.
- **Evidence strictness** — `#12`: at least 2 RFC/standards plus at least 1 OWASP item (or a noted exception).
- **Defensive depth** — when `defensive_scope` is non-empty: `#9` has at least 2 verification signals.
- **Reconciliation** — every `#10` item maps to `#8` or to an Mr R edge case.
- **Theory-first 70/30** — theory in `#3` / `#4`; defense in `#7`–`#10`.

---

## 8. Reference docs

| Document | Contents |
|----------|----------|
| [SKILL.md](../../SKILL.md) | Agent contract (runtime) |
| [role-glossary.md](role-glossary.md) | Persona names (SSoT) |
| [role-output-contract.md](role-output-contract.md) | Constraints for each Mr |
| [job-schema.md](job-schema.md) | `SecurityResearchJob` schema |
| [interactive-mode.md](interactive-mode.md) | Checkpoint, resume, amend (SSoT) |
| [prompt-template.md](prompt-template.md) | Copy-paste prompts (SSoT) |
| [README.md](README.md) | Pipeline overview |
| [knowledge-taxonomy.md](../knowledge-taxonomy.md) | Domain taxonomy fallback |
| [knowledge-base-topic-template.md](../knowledge-base-topic-template.md) | 12-section template |
