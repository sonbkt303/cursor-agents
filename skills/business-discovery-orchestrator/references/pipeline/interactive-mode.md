# Interactive mode (SSoT)

[`job-schema.md`](job-schema.md) | [`role-glossary.md`](role-glossary.md) | [`user-question-pack.md`](user-question-pack.md)

## Default

`execution_mode: interactive` is the **default** for business discovery (business risk > speed).

## Flow

```text
BusinessDiscoveryJob
  → R (domain_context) → Checkpoint [BLOCKING gate]
  → B (business_overview_draft) → Checkpoint
  → V (review_report + score) → Checkpoint [threshold + user approve]
  → W (business_overview) → Checkpoint [done]
```

This skill is step 1 of 3. When **Next** is `done`, name `@technical-overview-orchestrator` and stop. Do not start it.

## Per-turn rules

Emit **at most one** primary deliverable per turn:

| Turn | Output |
|------|--------|
| Start | `## BusinessDiscoveryJob` + create `output_dir` + write `job.yaml` |
| R | `domain_context.md` in `output_dir` + sync `job.yaml` + `## Checkpoint` |
| User answers | Update `blocking_questions` in `job.yaml` + `## Checkpoint` |
| B | `business_overview_draft.md` + sync `job.yaml` + `## Checkpoint` |
| V | `review_report.md` + sync `job.yaml` (`review.*`) + `## Checkpoint` |
| User approve / feedback | Update `user_gate` in `job.yaml` + `## Checkpoint` |
| W | `business_overview.md` + remove `business_overview_draft.md` (unless keep) + `job.yaml` `status: completed` + `## Checkpoint` |

## User input: AskQuestion (mandatory in Cursor)

Do **not** stop at checkpoint text alone. At **`user_blocking`** and **`user_review`**, call Cursor **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md).

- After **R**: one form with all BLOCKING items from `blocking_question_pack` in `domain_context.md`
- After **V**: one form — approve Writer / revise research / revise BA / stop
- If **0 BLOCKING**: one form — continue to BA or stop

Still emit `## Checkpoint` **above or below** the tool call so job state is visible in the transcript.

## Checkpoint block (mandatory)

```markdown
## Checkpoint

**Mode**: interactive
**Job**: `<job_id>`
**Completed**: R | B | V | ...
**Next**: B | V | user_blocking | user_review | W | done
**BLOCKING open**: <count>
**Review**: score `<n>` / 100 — verdict `<PASS|FAIL|N/A>`
**Awaiting**: ask_question | proceed

**User UI**: AskQuestion form (see user-question-pack.md) — not free-text commands

**Disk**: Updated: `artifacts/01-business-discovery/job.yaml` (and role artifact if written this turn)
```

### Legacy text replies (fallback)

Only if `AskQuestion` cannot run:

- `Proceed` — continue when no BLOCKING and gates satisfied
- `Answers: <paste>` — resolve BLOCKING questions after R
- `Approve writer` — score OK and proceed to W
- `Revise research: <feedback>` — retry R (increments retry.research)
- `Revise BA: <feedback>` — retry B
- `Abort` — stop; preserve job for resume

## Retry

- Max **2** retries per role (`retry.max_per_role`)
- Pass `review_report.md` **Re-review Criteria** verbatim on retry
- On `Revise research`, invalidate B and V until R re-completes

## Batch mode

Same order; may emit all artifacts in one response. Still **pause** if BLOCKING count > 0 or `require_user_approve` before W — emit checkpoint text asking user to continue.