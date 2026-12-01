# User question pack (SSoT)

Interactive module design **must not** rely on free-text reply commands as the primary UI.

Use Cursor **`AskQuestion`**. Keep `## Checkpoint` in chat. Pair every user gate with one `AskQuestion` call.

Related: [`interactive-mode.md`](interactive-mode.md) | [`job-schema.md`](job-schema.md)

## Who emits AskQuestion

| Runner | When |
|--------|------|
| Skill host (`@module-design-orchestrator`) | Project conflict, scope, platform accept, review gate |
| `orchestrator` (ModuleDesign) | Same gates |

## Project conflict (before any write)

When `artifacts/03-modules/index.yaml` exists and `project_name` ≠ the technical-overview project:

| id | prompt | options |
|----|--------|---------|
| `mod_project_conflict` | Folder `artifacts/03-modules/` already holds another project. What do you want to do? | `overwrite` (I copied the old folder aside — overwrite), `abort` (Stop) |

## Scope (before the job file)

Skip when `scope.resolved` is true.

Ask the module question first. Ask the feature question only after the module is known. Do not put both in one form.

When mục 3 has a single row, skip the module question and record that `Mxx`. When the chosen module has a single 4.1 group, ask `now` (design now) or `later` (defer) instead of a multi-select.

**Question 1** — `allow_multiple: false`. Options are the mục 3 rows. Use each row's `Mxx`, name, and slug as the label. `id` = the `Mxx` code.

| id | prompt |
|----|--------|
| `mod_module` | Which module should this run design? |

**Question 2** — `allow_multiple: true`. Options are that module's mục 4.1 groups. `id` is the English feature id from [`job-schema.md`](job-schema.md) (Feature id). The label shows the 4.1 name and the id, for example `Xác thực — auth`. A group the user does not select is `deferred` and has no file.

| id | prompt |
|----|--------|
| `mod_features` | Which capability groups should be designed in detail now? Unselected groups are recorded as deferred on the overview and get no file. The folder name is the English id. |

The host assigns each id before the form. An unlisted label gets a short English kebab-case id. Two groups in one module do not share an id. After the answer, the job stores `name` as the 4.1 label and `id` as the English file name. The user may correct an id in chat only before that feature's first draft exists.

Set `security_sensitive` from the group name. Identity and access groups are true. Monitoring, audit, and reporting (Giám sát, audit, báo cáo) are false.

If the user is adding features on resume, show only groups that are still `deferred`, plus an option to leave the set unchanged.

Emit `## Checkpoint` with `Next: platform` or `Next: A` when resolved.

## Platform accept

Skip when `platform.ready` is true. Show this after `platform_proposal.md` exists. One question, `allow_multiple: false`.

| id | prompt | options |
|----|--------|---------|
| `mod_platform` | Accept the platform proposal (runtime, database, API, auth)? | `accept` (Accept and reuse for every module), `adjust` (Adjust the proposal), `abort` (Stop) |

`accept`: host writes the four accepted rows into `platform_decisions.md` from the proposal. Set `platform.ready: true`. Next is A.

`adjust`: increment `platform.proposal_rounds`. A rewrites the proposal. After round 2, only `accept` and `abort` remain.

Do not accept a proposal that contradicts a fact already stated in the business overview. Stop with an upstream request instead.

## Review gate (after V, and after S when S ran)

One `AskQuestion` — **allow_multiple: false**:

| id | prompt | options |
|----|--------|---------|
| `mod_user_gate` | Module gate: {gate}. Overview {module_score}/100. What next? | See below |

| option `id` | When shown | label |
|-------------|------------|-------|
| `approve_writer` | gate PASS or PASS_WITH_NOTES, and security is PASS, PASS_WITH_NOTES, or skipped | **Approve and write the design** |
| `revise_design` | always | **Design feedback** — revise the draft in this pipeline |
| `revise_technical` | always | **Change the technical overview** — a capability group or a dependency is wrong |
| `revise_business` | always | **Change the business overview** — a module or a business fact is wrong |
| `proceed_anyway` | gate FAIL, or security FAIL | **Write anyway** (accept the risk) |
| `abort` | always | **Stop** — keep artifacts so the job can resume |

On `revise_design`, a second `AskQuestion`:

| id | prompt | options |
|----|--------|---------|
| `mod_design_feedback` | Where does the feedback apply? | `module_boundary` (Wrong module boundary), `data` (Wrong ER or table owner), `feature_flow` (Wrong flow in one feature), `stack_local` (Wrong module or feature decision), `other` (Other — add a note in chat) |

Then:

```yaml
user_gate:
  approved_for_writer: false
  override_threshold: false
  feedback: "<theme + note>"
  feedback_class: design
retry:
  architecture: 0
```

Next is A → V → S if required → this gate again.

On `revise_technical` or `revise_business`: write `upstream_change_request.md`, set `feedback_class` to `technical_source` or `business_source`, set `status: blocked_on_source`, and do not call A.

On `approve_writer` or `proceed_anyway`:

```yaml
user_gate:
  approved_for_writer: true
  feedback: ""
  override_threshold: false  # true if proceed_anyway while the gate or security is FAIL
```

## Legacy text replies (fallback)

Documented in [`interactive-mode.md`](interactive-mode.md#legacy-text-replies-fallback).
