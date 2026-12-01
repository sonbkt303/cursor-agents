# User question pack (SSoT)

Interactive business discovery **must not** rely on free-text reply commands (`Answers:`, `Approve writer`, …) as the primary UI.

Use Cursor **`AskQuestion`** so the user can **select options**. Keep `## Checkpoint` in chat for job state; pair every user gate with one or more `AskQuestion` calls.

Related: [`interactive-mode.md`](interactive-mode.md) | [`job-schema.md`](job-schema.md)

## Who emits AskQuestion

| Runner | When |
|--------|------|
| Skill host (`@business-discovery-orchestrator`) | After R (BLOCKING), after V (approve / revise), optional no-BLOCKING proceed |
| `orchestrator` (BusinessDiscovery) | Same gates — do not only paste checkpoint text |

## BLOCKING pack (after Research)

### In `domain_context.md`

Research agent **must** append a fenced YAML block `blocking_question_pack` (see `agents/domain-research-agent.md`).

Rules per item:

- `id` matches question table (`Q-1`, …)
- `prompt` = short text in the job language — same intent as the table question. Skill and agent instructions around the form are English
- **2–5 `options`** with stable `id` (kebab/snake) and clear `label`
- Last option **always**: `other` — label `Other / not sure yet (add a note in chat)`. When `locale` is `vi`: `Khác / chưa rõ (mô tả thêm trong chat)`
- `allow_multiple: true` only when the business question is genuinely multi-select (for example several modules in scope)
- Include one **synthesis option** when reasonable (for example "Both online and in store") instead of forcing guesswork
- If research can suggest a **default**, add option `use_default` with label citing assumption `A-n` from assumptions table

Orchestrator:

1. Filter items where table row `Blocking?` = YES and job `blocking_questions.resolved` is false
2. Call **`AskQuestion`** once with **all** BLOCKING items (one form, multiple questions)
3. Map answers back to job YAML:

```yaml
blocking_questions:
  count: <n>
  resolved: true
  answers:
    - id: Q-1
      selected: [q1_opt_b]
      labels: ["<label text>"]
      note: "<optional if user picked Other and typed in chat>"
```

4. Emit `## Checkpoint` with `Next: B` when resolved

**Do not** ask user to paste `Answers: Q-1=...` unless `AskQuestion` is unavailable (rare); then fall back to interactive-mode legacy text.

### No BLOCKING questions

Single `AskQuestion`:

| id | prompt | options |
|----|--------|---------|
| `brd_proceed_ba` | Continue to business analysis (BA)? | `proceed` (Continue), `abort` (Stop the pipeline) |

## Review gate (after V)

One `AskQuestion` — **allow_multiple: false**:

| id | prompt | options |
|----|--------|------------------------------|
| `brd_user_gate` | Review score: {score}/100 — {verdict}. What next? | See below |

**Options** (include all that apply to state):

| option `id` | When shown | label |
|-------------|------------|-------|
| `approve_writer` | score ≥ threshold AND verdict PASS or PASS_WITH_NOTES | **Approve and write the business overview** (Writer) |
| `proceed_anyway` | score < threshold OR FAIL but user may override | **Write the business overview anyway** (accept the risk) |
| `revise_research` | retry.research < max | **Revise research** — then ask one follow-up or a reason option |
| `revise_ba` | retry.ba < max | **Revise BA** — same follow-up |
| `abort` | always | **Stop** — keep artifacts so the job can resume |

If user picks `revise_research` or `revise_ba`, follow with **second** `AskQuestion` (checkbox) for common feedback themes from `review_report.md`, plus `other` — or ask one short free-text only for that follow-up (exception allowed).

On `approve_writer` or `proceed_anyway`:

```yaml
user_gate:
  approved_for_writer: true
  feedback: ""
  override_threshold: false  # true if proceed_anyway below threshold
```

## Optional mid-pipeline (batch / long R output)

If user must confirm scope **before** web research completes, use options — not prose. Prefer BLOCKING pack after R instead.

## Legacy text replies (fallback)

Documented in [`interactive-mode.md`](interactive-mode.md#legacy-text-replies-fallback) for scripts or environments without `AskQuestion`.