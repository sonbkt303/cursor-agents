# Role output contracts

Constraints per pipeline role. Artifact names: [`artifact-layout.md`](artifact-layout.md).

## O — Host (`module-design-orchestrator` / `orchestrator`)

- **Output dir**: `artifacts/03-modules/<Mxx>-<slug>/` per [`artifacts/README.md`](../../../../artifacts/README.md)
- **Output file (manifest)**: `job.yaml` — full `ModuleDesignJob` per [`job-schema.md`](job-schema.md). Also `index.yaml`
- **Must**: Check preconditions in `SKILL.md`. Hash both source files. AskQuestion for platform rows, the platform file review, the coding-convention go-ahead, convention sections, the convention file review, scope, open choices, and the review gate. Emit `## Tóm tắt` before the review-gate form
- **Must**: Write `platform_decisions.md` as English bullets when the four rows are `pending`, and write `coding_conventions.md` in English when the three sections are `pending`. Both files stay English even when `locale` is `vi`. Set `platform.ready` and `conventions.status` only after the user confirms that file
- **Must**: Pass paths, both hashes, `platform_decisions.md`, `choices.accepted`, `scope.features`, and `scope.note` to delegated agents. Do not paste a styled final
- **Must not**: Call `solution-decomposition-agent` or `adversarial-critic`. Edit `business_overview.md` or `technical_overview.md`. Design a feature the user left `deferred`. Accept platform rows, convention sections, or choice rows the user has not answered. Copy a platform or module `chosen` value into a lower file. Create a module job before platform is ready and conventions are accepted or deferred
- **Resume**: Read `index.yaml` first. Read the module `job.yaml` when the output dir is a module folder. Re-hash. Set `stale` when a hash differs

## A — Architecture (`architecture-agent`)

### Platform turn

- **When**: `platform.ready` is false and `platform_decisions.md` does not exist
- **Output file**: `artifacts/03-modules/platform_proposal.md` only
- **Must**: One recommendation and one rejected option for runtime, database, api, and auth. Write the chosen technology in English, because the host copies it into `platform_decisions.md`. Match a fact the business overview already states. Mark `Uncertain: yes` when the overview does not decide that row. On a rewrite turn, change only the sections the host names
- **Must not**: Write module or feature drafts in this turn. Mark the proposal as accepted. Propose choice parameters or coding conventions in this turn. Invent a module folder

### Convention turn

- **When**: `platform.ready` is true, `conventions.status` is `open`, and `coding_conventions.md` is not already the review copy (`Status: open` with every section `pending`)
- **Output file**: `artifacts/03-modules/coding_convention_proposal.md` only
- **Must**: One recommended practice and one rejected practice for Naming, Source tree, and Errors, logs, tests, written in English. The host copies the recommended practice into `coding_conventions.md`. Derive them from the accepted platform rows. On a rewrite turn, change only the section the host names
- **Must not**: Choose runtime, database, API style, or the auth mechanism. Write module or feature drafts. Mark the proposal as accepted. Write `coding_conventions.md` (the host writes that file for review)

### Choices turn

- **When**: `platform.ready` is true and `choices.resolved` is false
- **Output file**: `choice_proposal.md` in the module folder only
- **Must**: One recommended value and one rejected value for each parameter the accepted platform rows left open. A parameter used by two or more `in_scope` features goes under `## Module`. A parameter only one `in_scope` feature uses goes under `## Feature: <id>`. `Open: none` when every such parameter is already stored
- **Must not**: Write drafts. Ask runtime, database, API style, or the auth mechanism again. Add a row for a deferred feature. Repeat an ID already in `choices.accepted`

### Design turn

- **Input**: technical overview mục 3 and this module's 4.1, business overview section for that subsystem, `platform_decisions.md`, `choices.accepted`, `scope.features`, `scope.note`, untouched `features/<id>/feature.md` files, on retry the Re-review Criteria and any security findings verbatim
- **Output files**: `module_overview_draft.md` and `features/<id>/feature_draft.md` for each `in_scope` feature that this run is allowed to rewrite. `<id>` is the English folder name already on the job
- **Body**: the assigned template §B and §D as raw markdown. No CSS, no report-meta HTML. Locale per the job
- **Envelope**: **Draft envelope (A)** below
- **Must**: Catalog every 4.1 group. Logical ER includes deferred entities with no columns. Physical columns live only in the owning feature draft. Refresh the module table index from those drafts and from untouched finals
- **Must**: In module mục 3, record each `choices.accepted` row whose `layer` is `module`: a parameter of an accepted platform row, or a choice shared by two or more features in this module. Each row has one rejected option. A choice only one feature needs goes in that feature draft, from a `layer: feature` row
- **Must**: Cite `P-runtime`, `P-database`, `P-api`, and `P-auth` by ID. Cite a module decision by ID from a feature file. Do not copy `chosen` into the lower file
- **Must**: On retry, a disposition row for every finding: accept, rewrite, or reject, with a source citation. When `locale` is `vi` those values are chấp nhận, đổi cách viết, and bác. A Critical finding cannot disappear
- **Must not**: Add or drop a 4.1 group. Treat `scope.note` as permission to merge, split, or rename a group. Contradict an accepted platform row or reopen its mechanism. Put a single-feature choice on the module overview. Give a deferred feature a file. Copy source paragraphs. Write implementation code or coding conventions. Invent a value for a row the user left `undecided`

### Draft envelope (A)

File order for every draft. Writer copies only the body and drops the items in the template's draft-only list.

1. Title — `vi`: Bản nháp thiết kế (nội bộ). `en`: Design draft (internal)
2. Draft info table — columns: Project, Locale, Module, Feature (or `module`), Business hash, Technical hash, Platform ready
3. Source conflict — `vi` heading Mâu thuẫn nguồn, `en` Source conflict. Body is `None`, or a stop line: this change belongs in `<file> <section>`, and no design edits follow
4. Assumptions table — columns: ID, Statement, Source, Status. When `locale` is `vi` the headers are Nội dung, Nguồn, Trạng thái and the status values are `chưa chốt` / `đã xác nhận`. When `locale` is `en` the status values are `not decided` / `confirmed`
5. Body from the assigned template §D without the HTML style block
6. Feedback disposition — empty on the first write. Columns: Finding, Disposition (accept / rewrite / reject), Where changed, Source citation. When `locale` is `vi` those headers are Cách xử lý (chấp nhận / đổi cách viết / bác), Sửa ở đâu, Trích nguồn. One row per finding on a retry

### platform_proposal.md

Not a styled document. Sections, in order: Runtime, Database, API, Auth. Each section has `Status` (`open` or `pending`), `Uncertain` (`yes` or `no`), the recommended choice, one rejected choice, and why. A final line `Conflicts:` is `None` or a citation into the business overview.

### coding_convention_proposal.md

Not a styled document. Sections, in order: Naming, Source tree, Errors logs tests. Each section has `Status`, one recommended practice, one rejected practice, and why. Practices follow accepted platform rows.

## V — Review (`review-agent`)

- **Input**: module draft, each in-scope feature draft this run produced, `platform_decisions.md`, technical overview for this module, job `scope` and `quality_gate`
- **Output file**: `review_report.md`
- **Must**: Rubric tables per [`rubric.md`](rubric.md), one per file, then the module gate. Retry routing `A`
- **Artifact type**: `Module Design`
- **Must not**: Redesign the module or add a feature

## S — Security (`security-agent`)

- **When**: `security.required` is true and the module gate is PASS or PASS_WITH_NOTES
- **Input**: in-scope drafts whose `security_sensitive` is true, plus the module overview draft for context
- **Output file**: `security_report.md`
- **Mode**: Advise. **Domain**: App
- **Must**: Use the specialty report. FAIL the verdict when a Critical or High finding has no design control. PASS_WITH_NOTES when only medium or low remain
- **Must not**: Edit the drafts. Expand into features that are not in scope

## W — Writer (`writer-agent`)

- **Input**: Approved drafts, `platform_decisions.md`, both templates, `templates/document-style.md` §3, job meta
- **Output files**: `module_overview.md` (template module §D) and each in-scope `features/<id>/feature.md` (template feature §D)
- **Must**: Paste document-style §3 CSS, then the module template §C on the overview only. Locale per job. Keep deferred rows as catalog rows with no feature link. The folder name is the English id. The files inside are `feature.md` and `feature_draft.md`
- **Must not**: Copy draft-only sections. Change scope, platform rows, module decisions, table owners, or column lists. Copy a platform or module `chosen` value into a feature. Create a folder for a deferred feature. Write a flat `features/<id>.md`. Place one feature's files inside another feature's folder
- **Gate**: `user_gate.approved_for_writer: true` and module gate PASS or PASS_WITH_NOTES and security PASS, PASS_WITH_NOTES, or skipped — or `override_threshold: true`
- **After write**: delete `module_overview_draft.md` and each `features/<id>/feature_draft.md` from this run unless the user said `Keep draft after final`. Leave `test_scenarios.md` in place. A feature whose `feature.md` was replaced and already has `test_scenarios.md` is added to `tests.stale`

### Test draft turn

- **When**: `interactive.next_role` is `test_draft` and `tests.selected` lists one or more ids
- **Output files**: `features/<id>/test_scenarios_draft.md` for each selected id
- **Body**: `templates/test-scenarios-template.md` §B and §D, without the CSS block. Locale per the job. A draft info table names the project, locale, module, feature, and the `feature.md` path. Writer drops that table from the delivered file
- **Must**: Read that feature's `feature.md` only. Main flow from mục 2's success path. Minor flow from the other branches, the common-error paragraph, and mục 3 events. Edge case from mục 3 and mục 4 boundaries, plus mục 6 when that section states a trust boundary. One `report-item` per scenario. Every mục 1 node appears in the trace table. A result the design does not state goes to Mục 5 instead of an invented value
- **Must not**: Edit `feature.md`. Invent an error code, a column rule, or a branch. Paste CSS. Include a deferred feature. Copy another feature's scenarios

### Test file turn

- **When**: the user answered `yes` on `mod_test_review`
- **Output files**: `features/<id>/test_scenarios.md` for each id in `tests.selected`
- **Must**: Paste `templates/document-style.md` §3. Drop the draft info table. Keep the scenario text from the accepted draft
- **Must not**: Change a scenario's meaning. Edit `feature.md`. Add a scenario the draft does not have
- **After write**: delete each `test_scenarios_draft.md` from this run unless the user said `Keep draft after final`. Add the ids to `tests.delivered` and remove them from `tests.stale`

## User gates (not a role)

Host uses **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md). Prompts and option labels are Vietnamese. Technical terms stay in English.

1. **Before any write**: project-name conflict
2. **Platform**: one question per open row, then accept when all four are pending
3. **Conventions**: one question per open section, then accept or defer
4. **Scope**: module, then features plus the note question
5. **After the choice proposal**: one question per open row. Skip when `Open: none`
6. **After V and S**: `## Tóm tắt`, then approve / design feedback / upstream class / override / abort
7. **After design finals**: `mod_test_scenarios` when a candidate remains, then `mod_test_review` after the test draft. Skip both when no candidate remains
