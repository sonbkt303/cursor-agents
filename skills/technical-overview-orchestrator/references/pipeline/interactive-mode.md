# Interactive mode (SSoT)

[`job-schema.md`](job-schema.md) | [`role-glossary.md`](role-glossary.md) | [`user-question-pack.md`](user-question-pack.md)

## Default

`execution_mode: interactive` is the **default**.

## Flow

```text
TechnicalOverviewJob
  → [user: assumptions] 
  → P (technical_overview_draft) → Checkpoint
  → V (review_report + score) → Checkpoint [threshold + user approve]
  → W (technical_overview) → Checkpoint [done]
```

This skill is step 2 of 3. It starts only after business discovery is `completed`. When **Next** is `done`, name `@module-design-orchestrator` and stop. Do not start it.

User feedback after V returns to P, then V, then the user again. That path resets `retry.decomposition` to 0.

## Per-turn rules

Emit **at most one** primary deliverable per turn:

| Turn | Output |
|------|--------|
| Start | Preconditions, hash, `## TechnicalOverviewJob`, write `job.yaml` |
| User assumptions | Update `blocking_questions` in `job.yaml` + `## Checkpoint` |
| P | `technical_overview_draft.md` + sync `job.yaml` + `## Checkpoint` |
| V | `review_report.md` + sync `job.yaml` (`review.*`) + `## Checkpoint` |
| User approve / feedback | Update `user_gate` in `job.yaml` + `## Checkpoint` |
| W | `technical_overview.md` + remove draft (unless keep) + `status: completed` + `## Checkpoint` |

Agents read files from disk. The host passes paths, the source hash, and the latest feedback. It does not paste the styled overview.

## User input: AskQuestion (mandatory in Cursor)

Do **not** stop at checkpoint text alone. At **`user_blocking`** and **`user_review`**, call Cursor **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md).

- Before **P**: one form for the assumption pack, unless `blocking_questions.resolved` is true
- After **V**: one form — approve Writer / send feedback / write anyway / stop
- Different `project_name`: one form — archive then overwrite / stop

Still emit `## Checkpoint` so job state is visible in the transcript.

## Checkpoint block (mandatory)

```markdown
## Checkpoint

**Mode**: interactive
**Job**: `<job_id>`
**Completed**: P | V | ...
**Next**: P | V | user_blocking | user_review | W | done
**BLOCKING open**: <count>
**Source hash**: `<sha256>`
**Stale**: yes `<ids>` | no
**Review**: score `<n>` / 100 — verdict `<PASS|FAIL|N/A>`
**Producer retry**: `<retry.decomposition>` / 2
**Awaiting**: ask_question | proceed

**User UI**: AskQuestion form (see user-question-pack.md)

**Disk**: Updated: `artifacts/02-technical-overview/job.yaml`
```

### Legacy text replies (fallback)

Only if `AskQuestion` cannot run:

- `Answers: <paste>` — resolve assumption questions
- `Approve writer` — score OK and proceed to W
- `Revise decomposition: <feedback>` — retry P (does not increment `retry.decomposition`; that counter is for review FAIL only)
- `Proceed anyway` — set `override_threshold: true` and go to W
- `Abort` — stop; preserve the job

## Retry

- Max **2** consecutive review FAILs (`retry.max_per_role`)
- Pass `review_report.md` **Re-review Criteria** verbatim on FAIL retry
- Increment `retry.decomposition` only when V returns FAIL
- User feedback sets `retry.decomposition` back to 0, then P → V → user
- After 2 FAILs: stop, summarize, and AskQuestion (override or abort). Do not call P again until the user chooses

## Stale source

When `source.content_hash` changes:

1. Set `status: stale` and list added, removed, and renamed `module_index` ids
2. Keep `decisions.md` and unchanged 4.1 sections
3. P rewrites the changed subsystems only, then V scores the **whole** draft
4. A removed 2.2 row drops that module. An added row gets the next free `Mxx`. Existing codes stay

## Batch mode

Same order. Still **pause** if BLOCKING is unresolved or `require_user_approve` is true before W.
