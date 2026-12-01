# User question pack (SSoT)

Interactive technical overview **must not** rely on free-text reply commands as the primary UI.

Use Cursor **`AskQuestion`**. Keep `## Checkpoint` in chat. Pair every user gate with one `AskQuestion` call.

Related: [`interactive-mode.md`](interactive-mode.md) | [`job-schema.md`](job-schema.md)

## Who emits AskQuestion

| Runner | When |
|--------|------|
| Skill host (`@technical-overview-orchestrator`) | Before P (assumptions), after V, on project-name conflict |
| `orchestrator` (TechnicalOverview) | Same gates |

## Project conflict (before any write)

When `job.yaml` exists and `project_name` ≠ the business-discovery project:

| id | prompt | options |
|----|--------|---------|
| `tov_project_conflict` | Folder `artifacts/02-technical-overview/` already holds another job. What do you want to do? | `overwrite` (I copied the old folder aside — overwrite), `abort` (Stop) |

This skill does not create `artifacts/02-technical-overview/<project-slug>/`.

## Assumption pack (before P)

Skip when `blocking_questions.resolved` is true.

One `AskQuestion`, four questions. Each question's last option is the source-of-truth option. `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `Q-sites` | Which sites or branches does data access cover? | `one_site` (One site), `multi_site` (Several sites), `use_overview` (Follow the business overview; do not add an assumption) |
| `Q-auth` | How do people sign in, at the business level? | `local` (Internal accounts), `sso` (SSO / an existing company account), `undecided` (Not decided — record as an assumption), `use_overview` (Follow the business overview) |
| `Q-approval` | How deep is the shared approval chain? | `single` (One level), `multi` (Several levels), `use_overview` (Follow the business overview) |
| `Q-scope` | Who may see which unit's figures? | `by_org` (By unit on the org tree), `company` (The whole company, for people who are granted access), `use_overview` (Follow the business overview) |

Map answers into the job:

```yaml
blocking_questions:
  count: 4
  resolved: true
  answers:
    - id: Q-sites
      selected: [use_overview]
      labels: ["Follow the business overview; do not add an assumption"]
      note: ""
```

`undecided` and any option other than `use_overview` is an assumption. P records it as not decided (`chưa chốt` when `locale` is `vi`) unless the business overview already states that fact. Confirmed answers that match the overview may be written as decisions in `decisions.md` with source `Q-*`.

Emit `## Checkpoint` with `Next: P` when resolved.

## Review gate (after V)

One `AskQuestion` — **allow_multiple: false**:

| id | prompt | options |
|----|--------|---------|
| `tov_user_gate` | Review score: {score}/100 — {verdict}. What next? | See below |

| option `id` | When shown | label |
|-------------|------------|-------|
| `approve_writer` | score ≥ threshold AND verdict PASS or PASS_WITH_NOTES | **Approve and write the technical overview** |
| `revise_with_feedback` | always | **Send feedback to revise the draft** — then ask one follow-up |
| `proceed_anyway` | score < threshold OR FAIL | **Write anyway** (accept the risk) |
| `abort` | always | **Stop** — keep artifacts so the job can resume |

After `revise_with_feedback`, a second `AskQuestion`:

| id | prompt | options |
|----|--------|---------|
| `tov_feedback` | Where does the feedback apply? | `decomposition` (Wrong capability groups inside a module), `dependency` (Wrong dependency), `naming` (Wrong name or code), `assumption` (Wrong assumption), `other` (Other — add a note in chat) |

If the feedback adds, removes, or renames a subsystem, or contradicts the business overview: do not call P. Tell the user to update business discovery first.

On `approve_writer` or `proceed_anyway`:

```yaml
user_gate:
  approved_for_writer: true
  feedback: ""
  override_threshold: false  # true if proceed_anyway below threshold
```

On `revise_with_feedback`:

```yaml
user_gate:
  approved_for_writer: false
  override_threshold: false
  feedback: "<theme + note>"
retry:
  decomposition: 0
```

Then P → V → this gate again.

## Legacy text replies (fallback)

Documented in [`interactive-mode.md`](interactive-mode.md#legacy-text-replies-fallback).
