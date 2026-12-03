---
name: module-design-orchestrator
description: >-
  Module and feature design after an approved technical overview. Coordinates
  architecture-agent, review-agent (rubric), security-agent when a feature
  touches identity or access, and writer-agent. One module per job. The user
  picks which mục 4.1 groups to design. Locks the shared platform once, then
  optionally the API contract, the coding conventions, and the UI design system, then writes a module overview and in-scope
  feature designs under artifacts/03-modules/. After those files are locked,
  asks whether to write a test-scenario file for each feature that does not
  have one yet. After an accepted change, asks which other layers to
  update so the locked documents stay consistent.
disable-model-invocation: true
---

# Module Design Orchestrator

## What this skill does

Turn **one** module of a completed `technical_overview.md` into reviewed design files: a module overview and one detail file per feature the user chose.

A **module** is one `Mxx`. A **feature** is one capability group in that module's mục 4.1. Nodes inside the group (for example login inside authentication) stay in that feature file.

Pipeline: **[platform, if open] → [confirm platform_decisions] → [API contract?] → [contract, unless accepted or deferred] → [confirm api_contract] → [coding convention?] → [conventions, unless accepted or deferred] → [confirm coding_conventions] → [design system?] → [design system, unless accepted or deferred] → [confirm design system] → [user: module] → [user: features] → [choices, if a parameter is still open] → A → V → [S, if required] → [user] → W → [user: flow preview, when the design system is accepted and a feature has no preview] → [W ui-preview] → [user] → [user: test scenarios, when a locked feature has no test_scenarios.md] → [W test draft] → [user] → [W test file]**. An accepted change runs the consistency gate before the next question. See [`references/pipeline/consistency.md`](references/pipeline/consistency.md).

Do **not** call `solution-decomposition-agent` or `adversarial-critic`. Do **not** edit `business_overview.md` or `technical_overview.md`.

## Place in the design flow

Step 3 of 3. Run only after business discovery and the technical overview are both `completed`. On `status: completed`, stop, except when an in-scope feature has no `features/<id>/test_scenarios.md` and is not listed in `tests.skipped`. That case sets `status: tests` and asks the test question. It does not reopen the design. Another module is a new job of this skill. Do not reopen the technical overview or the business overview unless the user asks to change the source.

## How to invoke

Because `disable-model-invocation: true`, invoke explicitly:

1. `@module-design-orchestrator` in Cursor chat, or
2. First line: `Use module-design-orchestrator.`

User guide: [`references/pipeline/USER-GUIDE.md`](references/pipeline/USER-GUIDE.md). Prompts: [`references/pipeline/prompt-template.md`](references/pipeline/prompt-template.md).

Alternatively: `@orchestrator` with `Pipeline: ModuleDesign`.

## Skill routing

| Mode | When |
|------|------|
| `interactive` (**default**) | Platform rows, API contract, conventions, scope, review gate, user approves before Writer |
| `batch` | A then V in one response; still stop for platform rows, the API contract, conventions, scope, security when required, and `require_user_approve` |
| `single-role` | One of A / V only. The module `job.yaml` must already exist |

## Canonical references

- `references/pipeline/job-schema.md` — `ModuleDesignJob`
- `references/pipeline/artifact-layout.md` — paths under `artifacts/03-modules/`
- `references/pipeline/role-glossary.md` — A, V, S, W
- `references/pipeline/role-output-contract.md` — per-role I/O
- `references/pipeline/interactive-mode.md` — checkpoints (SSoT)
- `references/pipeline/consistency.md` — cross-layer scan after an accepted change
- `references/pipeline/user-question-pack.md` — AskQuestion (SSoT)
- `references/pipeline/rubric.md` — per-file scores and the module gate
- `agents/architecture-agent.md`, `agents/review-agent.md`, `agents/security-agent.md`, `agents/writer-agent.md`
- `docs/agent-role-boundary.md`
- `templates/module-overview-template.md`, `templates/feature-design-template.md`, `templates/test-scenarios-template.md`

## Preconditions (stop if any fail)

1. `artifacts/01-business-discovery/business_overview.md` exists and discovery `job.yaml` is `status: completed`.
2. `artifacts/02-technical-overview/technical_overview.md` exists and its `job.yaml` is `status: completed`.
3. The technical overview has mục 3 (module catalog) and a mục 4.1 block for every mục 3 row.
4. If `artifacts/03-modules/index.yaml` exists and `project_name` differs, **AskQuestion** archive-or-overwrite before writing. Archiving is the user's copy of `artifacts/03-modules/` aside.

## Response structure

### Interactive

1. Read both source jobs. Copy `locale` (default `vi`), `project_name`, and `customer_name` from the technical-overview job.
2. Compute SHA-256 of `business_overview.md` and of `technical_overview.md`.
3. **Project index.** Read or create `artifacts/03-modules/index.yaml` per `job-schema.md`. Platform rows, the API contract, and convention status live here, before any module folder exists. A missing `contract` key is `open`, unless `api_contract.md` already says `Status: accepted` or `Status: deferred`. A missing `conventions` key is `open`, unless `coding_conventions.md` already says `Status: accepted` or `Status: deferred`. A missing `design_system` key is `open`, unless `design-system/design-system.md` already says `Status: accepted` or `Status: deferred`. A missing `platform.frontend` is `undecided`.
4. **Platform.** If `platform.ready` is false and `platform_decisions.md` is not already the review copy, next role is `platform`. **A** writes `platform_proposal.md` only, with one section per `open` row, grouped Infra, Backend, then Frontend. Ask one question per open row. While `platform.frontend` is `undecided`, the same form asks whether the project has a frontend and does not ask the three frontend rows. **Yes** sets `frontend` to `yes` and the next turn asks those three rows. **Defer** sets `frontend` to `deferred` and those three rows to `deferred`. A row the user sets with the recommendation or the other option becomes `pending`. **Other** is one value for that row. **A** rewrites only that section, at most 6 times. When no required row is `open` and at least one row is `pending`, the host writes `platform_decisions.md` as English bullets and deletes the proposal. Bullets already accepted stay. Deferred frontend IDs are omitted. The file stays English even when `locale` is `vi`. `platform.ready` stays false. Ask whether that file is satisfactory. **Other** on that question is an edit to one bullet, at most 6 times. **Yes** sets `platform.ready` true. On resume, a bullet already in the file stays `accepted` and is not asked again. A missing required ID is `open`. Do not create a module job in this turn.
5. **API contract.** After platform is confirmed, if `contract.status` is `open`, ask whether to define the backend-frontend contract, defer it, or stop. Do not write the contract proposal in that same turn. Skip the question when the contract is already `accepted` or `deferred`.
6. **Contract.** When the user chose to define it, **A** writes `api_contract_proposal.md` only. Sections are Success, Error, Codes, and Pagination. With no further description, the response is `{ error, data, message, detail }`: success sets `error` to null and `message` to `success`; an error sets `error` to an opaque code such as `auth_001` or `common_001`, not a descriptive token such as `auth.validation_failed`. The proposal follows the locked `P-api` bullet and does not choose a stack row. The user answers one question per open section. When every section is `pending`, the host writes `api_contract.md` in English and deletes the proposal. The file stays English even when `locale` is `vi`. Ask whether that file is satisfactory. **Other** edits one section, at most 6 times. **Yes** sets `contract.status` to `accepted`. **Defer** records `deferred` and does not block design. Review does not score this file. Skip when status is `accepted` or `deferred`. `Contract: resume` sets status back to `open`. After yes or defer, ask the coding-convention question when conventions are `open`. Otherwise ask the module question.
7. **Next step.** After the contract is accepted or deferred, if `conventions.status` is `open`, ask whether to define coding conventions, defer them, or stop. Do not write the convention proposal in that same turn. Skip the question when conventions are already `accepted` or `deferred` and ask the design-system question when that gate is `open`. Otherwise ask the module question.
8. **Conventions.** When the user chose to define them, **A** writes `coding_convention_proposal.md` only. The proposal follows the locked platform bullets and the accepted API contract. It does not choose a stack row or a JSON envelope. When the contract is deferred, the errors section does not invent an envelope. The user answers one question per open section. When every section is `pending`, the host writes `coding_conventions.md` in English and deletes the proposal. The file stays English even when `locale` is `vi`. Ask whether that file is satisfactory. **Other** edits one section, at most 6 times. **Yes** sets `conventions.status` to `accepted`. **Defer** records `deferred` and does not block design. Review does not score this file. Skip when status is `accepted` or `deferred`. `Conventions: resume` sets status back to `open`. After yes or defer, ask the design-system question when `design_system.status` is `open`. Otherwise ask the module question.
9. **Next step.** After conventions are accepted or deferred, if `design_system.status` is `open`, ask whether to define the UI design system, defer it, or stop. Do not write the proposal in that same turn. Skip the question when the design system is already `accepted` or `deferred` and ask the module question instead.
10. **Design system.** When the user chose to define it, **A** writes `design_system_proposal.md` only. Any review edit that rewrites `theme.css` or `design-system.md` triggers a **preview sync** in that same host turn: **W** copies `theme.css` into `catalog.html` and every existing `ui-preview/*.html`, refreshes `ds-meta` per the Preview section, adds each affected in-scope id to `ui.stale`, and removes those ids from `ui.delivered`. Do not ask `mod_ui_preview` until the user accepts the design system (`yes` on `mod_design_system_review`). After accept, when `ui.stale` is non-empty on the module job, set `status: ui` and ask `mod_ui_preview` in that same response. `Design system: revise` (when already `accepted`) reopens review without deleting `design-system/` or previews. `Design system: resume` deletes `design-system/` and still marks existing preview ids stale on the module job. The proposal follows the locked `P-frontend-style` bullet and does not choose a stack row. When that row is deferred or is not Tailwind, tokens are CSS custom properties and components are plain `ds-*` rules in `theme.css`. When the bullet names Tailwind, `theme.css` is that major's stylesheet: `@import "tailwindcss"`, one `@theme` block, and `@layer components` whose `ds-*` classes `@apply` that version's utilities. Sections are Tokens, Components, and Preview. The Components section is the minimum kit in `job-schema.md`: logo, color roles, type scale, button sizes, shared form controls, dialog header/body/footer, toast separate from callout, table cell rhythm, pagination, six icons, and four spacing steps. `catalog.html` renders every variant. Do not add a question per component. A missing group is a Components edit. The user answers one question per open section. When every section is `pending`, the host writes `design-system/design-system.md` and `design-system/theme.css` in English, writes `design-system/catalog.html` by inlining `theme.css`, and deletes the proposal. The files stay English even when `locale` is `vi`. Ask whether those files are satisfactory. **Other** edits one section, at most 6 times. **Yes** sets `design_system.status` to `accepted`. **Defer** records `deferred` and does not block module design. Review does not score these files. `Design system: resume` sets status back to `open`. After yes or defer, ask the module question.
11. **Scope.** Recommend one module from mục 3 whose upstream dependencies are already `completed` or absent. The form still lists every mục 3 row. Naming a module in the prompt skips only the module question. After the module is known, show the feature breakdown from `user-question-pack.md`: one row per 4.1 group (name, English id, nodes inside the group, one sentence). Do not merge or split groups. Do not set `scope.resolved` until the user answers `mod_features` (or the single-group now/later question, or a legacy `Scope:` reply). A host guess is not an answer. Store `scope.note` from the note question. A note that adds, drops, merges, splits, or renames a 4.1 group writes `upstream_change_request.md` and stops. Unselected groups are `deferred`.
12. **`## ModuleDesignJob`** — YAML per `job-schema.md`. **Write** `job.yaml` under `artifacts/03-modules/<Mxx>-<slug>/` and update the module row on `index.yaml`. Copy `platform.ready` from the index. Do not write the job before the platform gate, the contract gate, the convention gate, and the design-system gate have all finished.
13. **Choices.** When `platform.ready` is true, the design system is `accepted` or `deferred`, and `choices.resolved` is false, **A** writes `choice_proposal.md` only. The user answers one question per open row. The host stores the answers on the job. Do not write drafts in this turn. `Open: none` sets `choices.resolved: true` with no form. Skip this step when `choices.resolved` is true for the current `in_scope` ids. A proposal never asks an accepted platform row or an API-contract section again.
14. If either source hash differs from the job, set `status: stale`. Rewrite drafts only for changed in-scope features and refresh the module ER index. Keep accepted platform rows, an accepted or deferred contract, accepted or deferred conventions, accepted choice rows, and finished feature files that are outside `stale.changed_features`. When a changed feature already has `test_scenarios.md`, add its id to `tests.stale` and remove it from `tests.skipped`. Do not delete the test file in this turn. The test question waits until the new `feature.md` is written.
15. **A** writes `module_overview_draft.md` and `features/<id>/feature_draft.md` for each `in_scope` feature. `<id>` is the English folder name from `job-schema.md`. No folder for a `deferred` feature. Place each accepted choice in the one layer named on the job. Cite a platform or module decision by ID. When `api_contract.md` is accepted, cite it for the success envelope, the error envelope, shared codes, and pagination. Do not copy a chosen value or an envelope into a lower file. Treat `scope.note` as emphasis inside the existing groups.
16. **V** writes `review_report.md` with one rubric table per file and a module gate (artifact type **Module Design**).
17. **`## Checkpoint`** after every step — **update** `index.yaml`. **Update** `job.yaml` once the module job exists. Then emit **`## Bước tiếp theo`** per `interactive-mode.md`. Name the next step in plain language and give the exact message or form action. Do not stop at `Next:` alone.
18. Below threshold, any file FAIL, or any Critical: retry A with Re-review Criteria verbatim, max `retry.max_per_role` (2). Then escalate. User feedback that stays in this pipeline resets `retry.architecture` to 0. That retry edits drafts. It does not open the choices form again.
19. At or above the module gate: if any in-scope feature has `security_sensitive: true`, run **S** (Advise, App) **before** the user gate. S FAIL (Critical or High) retries A, then V, then S, and counts toward the same retry max. S PASS or PASS_WITH_NOTES continues.
20. Wait for the user gate unless `require_user_approve` is false. In that message, before **AskQuestion**, emit **`## Tóm tắt`** per `user-question-pack.md`: gate, per-file scores, Critical and High findings, and each stored decision by ID and home. The form is still the answer.
21. User feedback class `design`: revise the owning row, then V again. Do not copy that value into a second file. When that revision rewrites a feature which already has `test_scenarios.md`, add its id to `tests.stale` and remove it from `tests.skipped` at the next design **W**. When that feature already has `ui-preview/<id>.html`, add its id to `ui.stale` and remove it from `ui.skipped` at the next design **W**. Do not ask the test question or redraw the preview during the design retry. Class `technical_source` or `business_source`: write `upstream_change_request.md`, set `status: blocked_on_source`, and stop. Do not edit the source files. A different stack row is `Adjust platform`, not a feature edit. `Adjust platform` sets `platform.frontend` to `undecided`, clears `choices.accepted`, sets `platform.review_rounds` to 0, and deletes `platform_decisions.md`. When the contract was `accepted`, set it back to `open` so it is proposed again after the new platform is confirmed. A `deferred` contract stays deferred. When conventions were `accepted`, set them back to `open` so they are proposed again after the new platform is confirmed. A `deferred` convention stays deferred. When the design system was `accepted`, set it back to `open` so `theme.css` is proposed again after the new platform is confirmed, because the preview follows `P-frontend-style`. A `deferred` design system stays deferred.
22. **W** writes `module_overview.md` and each in-scope `features/<id>/feature.md` only when the module gate is PASS or PASS_WITH_NOTES (or `override_threshold`) and `user_gate.approved_for_writer: true`. Delete the design drafts unless the user asked to keep them. A feature whose preview already exists and whose `feature.md` was replaced is added to `ui.stale`. The **host** delegates W, then **in the same response** runs step 30. Steps 23–26 run in that same response only when the consistency gate is `clear` or `stopped`. Do not stop after W alone.
23. **Flow preview (mandatory AskQuestion).** Run only when the consistency gate is `clear` or `stopped` and `index.yaml` `design_system.status` is `accepted` (sync `design-system/design-system.md` Status with the index). Not when the design system is `deferred` or `open`. An in-scope id is a candidate when it is not in `ui.skipped` and either `ui-preview/<id>.html` is missing or the id is in `ui.stale`. No candidate: continue to test candidates in this same response. One or more candidates: set `status: ui` and `interactive.next_role: user_ui`. Ask `mod_ui_preview` in this same response. Do not write HTML in that turn. When the design system is `deferred` or still `open`, skip this step.
24. **Preview files.** After the user chooses which candidates to draw, **W** writes `ui-preview/index.html` and `ui-preview/<id>.html`. File names use the feature id only. After `ds-banner`, each page includes `ds-meta` per `design-system.md`. Markup uses `ds-*` classes from `design-system/theme.css` and no other color, type, or one-off class. When `P-frontend-style` names Tailwind, inline `theme.css` in `<style type="text/tailwindcss">` and load `@tailwindcss/browser@<major>`. The browser build rejects a local `@import`, so the style tag is a copy of `theme.css`. When the style row is deferred or is not Tailwind, link `theme.css` as plain CSS. Before the frames, after the title, **W** writes a **usage-scenario strip** (`ds-steps` / `ds-step`) in dependency order from mục 1 nodes, mục 2 branches, mục 3 operations, and mục 6 actors. A later step uses only an entity an earlier step creates. Each step the design already names is **screen-complete** for that step (list, create, edit, delete confirm, detail, empty, validation, toast or banner as that step implies — concrete fields and copy, not one sparse frame per mục 1 node). Sample rows continue across frames. Each frame cites the scenario step, the feature id, the mục 1 node, and the operation. A step the design does not name is a gap on the strip and has no screen. Fields, branches, and messages come from that `feature.md` and, when accepted, from `api_contract.md`. On-screen error text is the client-safe `message`. Set `ui.status` to `review` and ask `mod_ui_review` in that same response.
25. **Preview review.** `yes` marks the selected ids delivered and removes them from `ui.stale`. `yes` applies when every mục 1 node has at least one step, every frame belongs to one step, order and sample data match, and the page adds no field or branch outside the design. A picture that does not match — wrong step order, a missing screen, sample data that does not continue, collapsed steps, or a sơ sài / sketch-only frame — is rewritten from `feature.md` with the scenario strip and screen completeness, at most 6 times. A gap the user wants added, or a note that the business flow is wrong, is design feedback: return to A, and do not treat the HTML as the spec. When no preview candidate remains, continue to test candidates.
26. **Test candidates.** An in-scope id is a candidate when it is not in `tests.skipped` and either `features/<id>/test_scenarios.md` is missing or the id is in `tests.stale`. A missing `tests` key means `skipped` and `stale` are empty. No candidate: set `status: completed` and `interactive.next_role: done`. One or more candidates: set `status: tests` and `interactive.next_role: user_tests`. Ask `mod_test_scenarios` in this same response only when the consistency gate is `clear` or `stopped`. Do not write a test draft in this turn. Review does not score test files.
27. **Test draft.** After the user chooses which candidates to write, **W** writes `features/<id>/test_scenarios_draft.md` only, from `templates/test-scenarios-template.md`, with no CSS. The source is that feature's `feature.md`. Each scenario is one observable outcome in one sentence, one design operation per card, in mục 1 dependency order, classed as main flow, minor flow, or edge case. Set `tests.status` to `review` and `interactive.next_role` to `user_test_review`. Ask `mod_test_review` in that same response.
28. **Test file.** After the user accepts the draft, **W** writes `features/<id>/test_scenarios.md`, deletes the test draft unless the user asked to keep it, adds the id to `tests.delivered`, and removes it from `tests.stale`. Ask again when a candidate remains. Otherwise set `status: completed`.
29. On **completed**: leave `deferred` features with no folder. Keep `choice_proposal.md`. Name one next module that is still not `completed`, using the same dependency rule as the scope step, and stop. Another module is a new job of this skill. Do not start it. `Skip` on the test question records the current candidates in `tests.skipped` and completes the same way. Do not reach this step while `consistency.status` is `review` or `applying`.
30. **Consistency.** After the user confirms the platform file, accepts or defers the API contract, coding conventions, or the design system, or Writer finishes the design finals, run [`references/pipeline/consistency.md`](references/pipeline/consistency.md) before the next question. An empty break list continues at `consistency.resume_next`. A break list asks which layers to update. Apply one queued layer per turn, upper layer first. At most 6 rounds, then list what remains and stop the loop.

### Batch

Same gates. Emit paths per `artifact-layout.md`. Final files exist only when approved. Still pause for the flow-preview question when the design system is accepted, and for the test question and the test-draft review, before `status: completed`.

## Source of truth

| Content | Owner | Other docs |
|---------|--------|------------|
| Goals, process, roles, pain, subsystem list | `business_overview.md` | Link. Do not copy paragraphs |
| `Mxx`, slug, dependency, 4.1 groups | `technical_overview.md` + `decisions.md` | Do not add, drop, or rename a group |
| Infra, database, backend runtime, backend framework, API style, auth mechanism, and frontend framework, build, and style unless that group is deferred. Plus an accepted integration bullet (id type, time) | `artifacts/03-modules/platform_decisions.md` | English bullets. Cited by ID. Not reopened and not copied into a feature. `platform.ready` needs every non-deferred required bullet |
| Success envelope, error envelope, shared error codes, pagination | `artifacts/03-modules/api_contract.md` | English. Written after platform is confirmed. `deferred` does not block design. Review does not score this file. A feature cites it and does not invent a second envelope |
| A parameter of an accepted platform bullet, or a choice shared by two or more in-scope features | Module overview, mục 3 | Asked once on the choices form. One rejected option. A feature cites the ID |
| Coding conventions | `artifacts/03-modules/coding_conventions.md` | English. Written for review, then locked when the user confirms that file. `deferred` does not block design. Review does not score this file. A design turn does not copy it into a feature |
| UI design system | `artifacts/03-modules/design-system/design-system.md` and `theme.css` | English. Follows `P-frontend-style`. `deferred` does not block module design. Review does not score it. Feature HTML uses `ds-*` and does not restyle a screen. A later UI maps the same classes and tokens onto the locked style tool |
| A choice only one in-scope feature needs | That feature, mục 5 | Asked once on the choices form. Absent from the module overview |
| Logical ER and table ownership | Module overview | Entity names for every 4.1 group. Columns are not written here |
| Columns, keys, indexes | The owning feature file | Only `in_scope` features. One table, one owner. Path `features/<id>/feature.md` |
| Flow preview | `<module>/ui-preview/<id>.html` | Written after design finals, and only when the design system is accepted. Screen-complete HTML for each feature (list, dialogs, confirms, toasts, errors as the feature names). `feature.md` wins if the HTML disagrees. Review does not score it |
| Test scenarios | `features/<id>/test_scenarios.md` | Written after the user accepts the test draft. One observable outcome per scenario, from that feature file, classed as main flow, minor flow, or edge case. Review does not score this file |

Conflict order: business overview, then technical overview, then platform decisions, then the API contract, then coding conventions, then the design system, then the module overview, then the feature file, then the flow preview, then test scenarios. A disagreement is a consistency break. The user chooses sửa ngay, để sau, or giữ nguyên. Sửa ngay on the business overview or the technical overview writes `upstream_change_request.md` and stops. Sửa ngay on a gate this pipeline owns reopens that gate. Sửa ngay on another module waits until that module job is resumed. Giữ nguyên records the pair and does not ask it again.

## Data rules

- A deferred feature has entity names on the module ER, no columns, and no decision row.
- The module table index lists table, owner feature, and status. It does not repeat column lists.
- A module decision is a parameter of an accepted platform row, or a choice shared by two or more features in this module.
- Feature folders use English ids. Inside each folder the design files are `feature.md` and `feature_draft.md`. After the test question is accepted, the same folder also holds `test_scenarios.md` and, until delivery, `test_scenarios_draft.md`. The rule is [`references/pipeline/job-schema.md`](references/pipeline/job-schema.md), section Feature id.
- After a feature schema changes, A refreshes that index from the feature drafts and from any `features/<id>/feature.md` left untouched this run.

## Security

Set `security_sensitive: true` when the 4.1 group name is about identity or access. Match either language: xác thực, đăng nhập, phiên, mật khẩu, token, phân quyền, vai trò, quyền, auth, login, session, password, rbac. Monitoring, audit, and reporting (Giám sát, audit, báo cáo) stay false unless the user marks them. If any in-scope feature is sensitive, S runs after V passes and before the user sees the draft.

## Artifact layout

Repo: [`artifacts/README.md`](../../artifacts/README.md). Pipeline SSoT: [`references/pipeline/artifact-layout.md`](references/pipeline/artifact-layout.md).

**Resume:** `Output dir: artifacts/03-modules` continues at the first open project gate on `index.yaml`. `Output dir: artifacts/03-modules/<Mxx>-<slug>` reads that `job.yaml` first. If platform is not ready, return to the platform gate before the contract, conventions, choices, or drafts. If the contract is `open`, run that gate before conventions. If conventions are `open`, run that gate before the design system. If the design system is `open`, run that gate before choices or drafts. When `status` is `ui`, continue at `interactive.next_role` (`user_ui`, `ui_write`, or `user_ui_review`) and do not return to A. When `status` is `tests`, continue at `interactive.next_role` (`user_tests`, `test_draft`, `user_test_review`, or `test_write`) and do not return to A. When `consistency.status` is `applying`, continue that handoff or reopened gate before preview or tests. When `consistency.later` is non-empty, `asked_later` is false, and `expected` is false, ask the consistency form before preview or tests. Recompute both source hashes. If either changed, `status: stale` before A. `blocked_on_source` stays blocked until a hash changes and the user says to resume.

## Orchestrator integration

When `orchestrator` runs `ModuleDesign`, emit Pipeline Status, pass artifact **paths**, and map review FAIL or security FAIL → retry A.

## Example first line

```text
Use module-design-orchestrator.
Execution mode: interactive
Technical overview: artifacts/02-technical-overview/technical_overview.md
Output dir: artifacts/03-modules
```
