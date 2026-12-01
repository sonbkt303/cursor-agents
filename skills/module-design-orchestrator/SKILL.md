---
name: module-design-orchestrator
description: >-
  Module and feature design after an approved technical overview. Coordinates
  architecture-agent, review-agent (rubric), security-agent when a feature
  touches identity or access, and writer-agent. One module per job. The user
  picks which mục 4.1 groups to design. Locks platform stack once, then writes
  a module overview and in-scope feature designs under artifacts/03-modules/.
disable-model-invocation: true
---

# Module Design Orchestrator

## What this skill does

Turn **one** module of a completed `technical_overview.md` into reviewed design files: a module overview and one detail file per feature the user chose.

A **module** is one `Mxx`. A **feature** is one capability group in that module's mục 4.1. Nodes inside the group (for example login inside authentication) stay in that feature file.

Pipeline: **[user: scope] → [platform, if open] → [choices, if a parameter is still open] → A → V → [S, if required] → [user] → W**

Do **not** call `solution-decomposition-agent` or `adversarial-critic`. Do **not** edit `business_overview.md` or `technical_overview.md`.

## Place in the design flow

Step 3 of 3. Run only after business discovery and the technical overview are both `completed`. On `status: completed`, stop. Another module is a new job of this skill. Do not reopen the technical overview or the business overview unless the user asks to change the source.

## How to invoke

Because `disable-model-invocation: true`, invoke explicitly:

1. `@module-design-orchestrator` in Cursor chat, or
2. First line: `Use module-design-orchestrator.`

User guide: [`references/pipeline/USER-GUIDE.md`](references/pipeline/USER-GUIDE.md). Prompts: [`references/pipeline/prompt-template.md`](references/pipeline/prompt-template.md).

Alternatively: `@orchestrator` with `Pipeline: ModuleDesign`.

## Skill routing

| Mode | When |
|------|------|
| `interactive` (**default**) | Scope, platform accept, review gate, user approves before Writer |
| `batch` | A then V in one response; still stop for scope, platform accept, security when required, and `require_user_approve` |
| `single-role` | One of A / V only. The module `job.yaml` must already exist |

## Canonical references

- `references/pipeline/job-schema.md` — `ModuleDesignJob`
- `references/pipeline/artifact-layout.md` — paths under `artifacts/03-modules/`
- `references/pipeline/role-glossary.md` — A, V, S, W
- `references/pipeline/role-output-contract.md` — per-role I/O
- `references/pipeline/interactive-mode.md` — checkpoints (SSoT)
- `references/pipeline/user-question-pack.md` — AskQuestion (SSoT)
- `references/pipeline/rubric.md` — per-file scores and the module gate
- `agents/architecture-agent.md`, `agents/review-agent.md`, `agents/security-agent.md`, `agents/writer-agent.md`
- `docs/agent-role-boundary.md`
- `templates/module-overview-template.md`, `templates/feature-design-template.md`

## Preconditions (stop if any fail)

1. `artifacts/01-business-discovery/business_overview.md` exists and discovery `job.yaml` is `status: completed`.
2. `artifacts/02-technical-overview/technical_overview.md` exists and its `job.yaml` is `status: completed`.
3. The technical overview has mục 3 (module catalog) and a mục 4.1 block for every mục 3 row.
4. If `artifacts/03-modules/index.yaml` exists and `project_name` differs, **AskQuestion** archive-or-overwrite before writing. Archiving is the user's copy of `artifacts/03-modules/` aside.

## Response structure

### Interactive

1. Read both source jobs. Copy `locale` (default `vi`), `project_name`, and `customer_name` from the technical-overview job.
2. Compute SHA-256 of `business_overview.md` and of `technical_overview.md`.
3. **Scope.** Read mục 3 and the selected module's 4.1 groups. Naming a module in the prompt skips only the module question. In the same user-visible message, before **AskQuestion**, show the feature breakdown from `user-question-pack.md`: one row per 4.1 group (name, English id, nodes inside the group, one sentence). Do not merge or split groups. Do not set `scope.resolved` until the user answers `mod_features` (or the single-group now/later question, or a legacy `Scope:` reply). A host guess is not an answer. If `scope.resolved` is true without that answer, set it back to false and ask. Unselected groups are `deferred`.
4. **`## ModuleDesignJob`** — YAML per `job-schema.md`. **Write** `job.yaml` under `artifacts/03-modules/<Mxx>-<slug>/` and update `artifacts/03-modules/index.yaml`.
5. **Platform.** If `platform_decisions.md` lacks an accepted row for runtime, database, api, and auth, next role is `platform`. **A** writes `platform_proposal.md` only. The user accepts or adjusts it. Accepted rows are written to `platform_decisions.md`. Do not write feature drafts in this turn.
6. **Choices.** When `platform.ready` is true and `choices.resolved` is false, **A** writes `choice_proposal.md` only. The user answers one question per open row. The host stores the answers on the job. Do not write drafts in this turn. `Open: none` sets `choices.resolved: true` with no form. Skip this step when `choices.resolved` is true for the current `in_scope` ids. A proposal never asks runtime, database, API style, or the auth mechanism again.
7. If either source hash differs from the job, set `status: stale`. Rewrite drafts only for changed in-scope features and refresh the module ER index. Keep accepted platform rows, accepted choice rows, and finished feature files that are outside `stale.changed_features`.
8. **A** writes `module_overview_draft.md` and `features/<id>/feature_draft.md` for each `in_scope` feature. `<id>` is the English folder name from `job-schema.md`. No folder for a `deferred` feature. Place each accepted choice in the one layer named on the job. Cite a platform or module decision by ID. Do not copy its chosen value into a lower file.
9. **V** writes `review_report.md` with one rubric table per file and a module gate (artifact type **Module Design**).
10. **`## Checkpoint`** after every step — **update** `job.yaml`. Then emit **`## Bước tiếp theo`** per `interactive-mode.md`. Name the next step in plain language and give the exact message or form action. Do not stop at `Next:` alone.
11. Below threshold, any file FAIL, or any Critical: retry A with Re-review Criteria verbatim, max `retry.max_per_role` (2). Then escalate. User feedback that stays in this pipeline resets `retry.architecture` to 0. That retry edits drafts. It does not open the choices form again.
12. At or above the module gate: if any in-scope feature has `security_sensitive: true`, run **S** (Advise, App) **before** the user gate. S FAIL (Critical or High) retries A, then V, then S, and counts toward the same retry max. S PASS or PASS_WITH_NOTES continues.
13. Wait for the user gate unless `require_user_approve` is false. In that message, before **AskQuestion**, emit **`## Tóm tắt`** per `user-question-pack.md`: gate, per-file scores, Critical and High findings, and each stored decision by ID and home. The form is still the answer.
14. User feedback class `design`: revise the owning row, then V again. Do not copy that value into a second file. Class `technical_source` or `business_source`: write `upstream_change_request.md`, set `status: blocked_on_source`, and stop. Do not edit the source files. A different runtime, database, API style, or auth mechanism is `Adjust platform`, not a feature edit.
15. **W** writes `module_overview.md` and each in-scope `features/<id>/feature.md` only when the module gate is PASS or PASS_WITH_NOTES (or `override_threshold`) and `user_gate.approved_for_writer: true`.
16. On **completed**: delete drafts unless the user asked to keep them. Leave `deferred` features with no folder. Keep `choice_proposal.md`. This is the last stage. Another module is a new job of this skill. Stop.

### Batch

Same gates. Emit paths per `artifact-layout.md`. Final files exist only when approved.

## Source of truth

| Content | Owner | Other docs |
|---------|--------|------------|
| Goals, process, roles, pain, subsystem list | `business_overview.md` | Link. Do not copy paragraphs |
| `Mxx`, slug, dependency, 4.1 groups | `technical_overview.md` + `decisions.md` | Do not add, drop, or rename a group |
| Runtime, database, API style, auth mechanism, plus an accepted integration row (id type, time, error envelope, pagination) | `artifacts/03-modules/platform_decisions.md` | Cited by ID. Not reopened and not copied into a feature. `platform.ready` needs only the four required rows |
| A parameter of an accepted platform row, or a choice shared by two or more in-scope features | Module overview, mục 3 | Asked once on the choices form. One rejected option. A feature cites the ID |
| Coding conventions | `artifacts/03-modules/coding_conventions.md` | Not read or scored by this pipeline |
| A choice only one in-scope feature needs | That feature, mục 5 | Asked once on the choices form. Absent from the module overview |
| Logical ER and table ownership | Module overview | Entity names for every 4.1 group. Columns are not written here |
| Columns, keys, indexes | The owning feature file | Only `in_scope` features. One table, one owner. Path `features/<id>/feature.md` |

Conflict order: business overview, then technical overview, then platform decisions, then the module overview, then the feature file. A lower document that disagrees is the one that changes. Changing a higher document is an upstream request, not an edit in this pipeline.

## Data rules

- A deferred feature has entity names on the module ER, no columns, and no decision row.
- The module table index lists table, owner feature, and status. It does not repeat column lists.
- A module decision is a parameter of an accepted platform row, or a choice shared by two or more features in this module.
- Feature folders use English ids. Inside each folder the files are `feature.md` and `feature_draft.md`. The rule is [`references/pipeline/job-schema.md`](references/pipeline/job-schema.md), section Feature id.
- After a feature schema changes, A refreshes that index from the feature drafts and from any `features/<id>/feature.md` left untouched this run.

## Security

Set `security_sensitive: true` when the 4.1 group name is about identity or access. Match either language: xác thực, đăng nhập, phiên, mật khẩu, token, phân quyền, vai trò, quyền, auth, login, session, password, rbac. Monitoring, audit, and reporting (Giám sát, audit, báo cáo) stay false unless the user marks them. If any in-scope feature is sensitive, S runs after V passes and before the user sees the draft.

## Artifact layout

Repo: [`artifacts/README.md`](../../artifacts/README.md). Pipeline SSoT: [`references/pipeline/artifact-layout.md`](references/pipeline/artifact-layout.md).

**Resume:** `Output dir: artifacts/03-modules/<Mxx>-<slug>` — read that `job.yaml` first. Recompute both source hashes. If either changed, `status: stale` before A. `blocked_on_source` stays blocked until a hash changes and the user says to resume.

## Orchestrator integration

When `orchestrator` runs `ModuleDesign`, emit Pipeline Status, pass artifact **paths**, and map review FAIL or security FAIL → retry A.

## Example first line

```text
Use module-design-orchestrator.
Execution mode: interactive
Technical overview: artifacts/02-technical-overview/technical_overview.md
Output dir: artifacts/03-modules
```
