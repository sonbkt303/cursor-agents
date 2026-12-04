# Role output contracts

Constraints per pipeline role. Artifact names: [`artifact-layout.md`](artifact-layout.md).

## O — Host (`module-design-orchestrator` / `orchestrator`)

- **Output dir**: `artifacts/03-modules/<Mxx>-<slug>/` per [`artifacts/README.md`](../../../../artifacts/README.md)
- **Output file (manifest)**: `job.yaml` — full `ModuleDesignJob` per [`job-schema.md`](job-schema.md). Also `index.yaml`
- **Must**: Check preconditions in `SKILL.md`. Hash both source files and run `extract_inputs.py` on each `inputs/` directory that exists. AskQuestion for platform rows, the frontend gate, the platform file review, the API-contract go-ahead, contract sections, the contract file review, the coding-convention go-ahead, convention sections, the convention file review, the design-system go-ahead, design-system sections, the design-system file review, the main-layout go-ahead, main-layout sections, the main-layout file review, the module-menu question, scope, open choices, and the review gate. Emit `## Tóm tắt` before the review-gate form. **After an accept listed in `consistency.md`**, run that gate before the next question. **After Writer returns design finals in the same host turn**, run the consistency gate first. When that gate is `clear` or `stopped` and the main layout is accepted and this module is not in `layout.nav_asked`, call `mod_layout_nav_add` first. Call `mod_ds_preview_sync` when `design_system.status` is `accepted` and `design_system.previews_dirty` is true. Call `mod_ui_preview` only when that gate is `clear` or `stopped`, `design_system.status` is `accepted`, `previews_dirty` is false, and a draw candidate remains; then `mod_test_scenarios` when a test candidate remains
- **Must**: Write `A-foundation/platform_decisions.md` as English bullets when every non-deferred row is `pending` or already `accepted`, write `A-foundation/api_contract.md` in English when the four sections are `pending`, and write `A-foundation/coding_conventions.md` in English when the three sections are `pending`. These files stay English even when `locale` is `vi`. Set `platform.ready`, `contract.status`, and `conventions.status` only after the user confirms that file
- **Must**: Pass paths, both hashes, every `source.inputs` working path, `platform_decisions.md`, `api_contract.md` when it is accepted, `choices.accepted`, `scope.features`, and `scope.note` to delegated agents. Do not paste a styled final
- **Must**: One-off scripts follow Scratch scripts in [`artifact-layout.md`](artifact-layout.md). Write them only under `tools/_scratch/`. Delete the script and its bytecode in the same turn it succeeds. Leave `tools/serve_ui_preview.py`, `tools/convert_md_to_docx.py`, `tools/extract_inputs.py`, setup scripts, and every file under `artifacts/` in place. Ask when reuse is unclear
- **Must not**: Call `solution-decomposition-agent` or `adversarial-critic`. Edit `business_overview.md` or `technical_overview.md`. Design a feature the user left `deferred`. Accept platform rows, contract sections, convention sections, or choice rows the user has not answered. Copy a platform or module `chosen` value into a lower file. Create a module job before platform is ready and the contract and conventions are accepted or deferred. Apply a consistency `now` to more than one layer in one turn, or design a module that has no folder
- **Resume**: Read `index.yaml` first. Read the module `job.yaml` when the output dir is a module folder. Run `extract_inputs.py` on each `inputs/` that exists. Re-hash. Set `stale` when a business, technical, or inputs working hash differs

## A — Architecture (`architecture-agent`)

### Platform turn

- **When**: `platform.ready` is false and the review copy is not already waiting
- **Output file**: `artifacts/03-modules/A-foundation/platform_proposal.md` only
- **Must**: One recommendation and one rejected option for each `open` row, grouped Infra, Backend, then Frontend. Include the Frontend group while `platform.frontend` is `undecided` or `yes`. Omit it when `platform.frontend` is `deferred`. Write the chosen technology in English, because the host copies it into `platform_decisions.md`. Match a fact the business overview already states. Mark `Uncertain: yes` when the overview does not decide that row. On a rewrite turn, change only the sections the host names
- **Must not**: Write module or feature drafts in this turn. Mark the proposal as accepted. Propose the JSON contract, choice parameters, or coding conventions in this turn. Invent a module folder. Rewrite a row that is already `accepted`

### Contract turn

- **When**: `platform.ready` is true, `contract.status` is `open`, and `api_contract.md` is not already the review copy (`Status: open` with every section `pending`)
- **Output file**: `artifacts/03-modules/A-foundation/api_contract_proposal.md` only
- **Must**: One recommended shape and one rejected shape for Success, Error, Codes, and Pagination, written in English. The host copies the recommended shape into `api_contract.md`. With no further user description, recommend the default in `job-schema.md`: fields `error`, `data`, `message`, `detail`; success has `error` null and `message` `success`; an error code is `auth_001` or `common_001`, never a descriptive token such as `auth.validation_failed`. Derive pagination from the accepted `P-api` bullet and place page fields inside `data`. On a rewrite turn, change only the section the host names
- **Must not**: Choose a stack row. Write module or feature drafts. Mark the proposal as accepted. Write `api_contract.md` (the host writes that file for review)

### Convention turn

- **When**: `platform.ready` is true, the contract is `accepted` or `deferred`, `conventions.status` is `open`, and `coding_conventions.md` is not already the review copy (`Status: open` with every section `pending`)
- **Output file**: `artifacts/03-modules/A-foundation/coding_convention_proposal.md` only
- **Must**: One recommended practice and one rejected practice for Naming, Source tree, and Errors, logs, tests, written in English. The host copies the recommended practice into `coding_conventions.md`. Derive them from the accepted platform rows and, when accepted, from `api_contract.md`. On a rewrite turn, change only the section the host names
- **Must not**: Choose a stack row or a JSON envelope. Write module or feature drafts. Mark the proposal as accepted. Write `coding_conventions.md` (the host writes that file for review)

### Design-system turn

- **When**: `platform.ready` is true, the contract and conventions are `accepted` or `deferred`, `design_system.status` is `open`, and `B-design-system/design-system.md` is not already the review copy
- **Output file**: `artifacts/03-modules/B-design-system/design_system_proposal.md` only
- **Must**: One recommended choice and one rejected choice for Tokens, Components, and Preview, written in English. Follow the locked `P-frontend-style` bullet. When that bullet names Tailwind, recommend that major's `@theme` tokens and `ds-*` component classes that `@apply` its utilities. When that bullet is deferred or names another style tool, recommend the same `ds-*` names as plain CSS custom properties. The Components choice is the minimum kit in `job-schema.md`: logo, color roles, type scale, button sizes, shared form controls, dialog header/body/footer, toast separate from callout, table cell rhythm, pagination, six icons, and four spacing steps. The rejected Components choice is a thin set with one button size, one font, a dot for a logo, and a padded-box dialog. `catalog.html` must render every variant. On a rewrite turn, change only the section the host names
- **Must not**: Choose a stack row. Write module or feature drafts. Mark the proposal as accepted. Write `B-design-system/` (the host writes those files)

### Main-layout turn

- **When**: `platform.ready` is true, the contract and conventions are `accepted` or `deferred`, `design_system.status` is `accepted`, `layout.status` is `open`, and `C-main-layout/main-layout.md` is not already the review copy
- **Output file**: `artifacts/03-modules/C-main-layout/main_layout_proposal.md` only
- **Must**: One recommended choice and one rejected choice for Regions, Navigation, and Context, written in English. The host copies them into `main-layout.md` and draws `main-layout.html`. Regions name the sidebar, the top bar, and the content area. Navigation names illustrative menu items and the active, collapsed, and narrow-screen states. Context states that the HTML is a filled post-login mock, that sample content is not a feature spec, and that pre-login screens stay off the page. Use `ds-*` classes only. On a rewrite turn, change only the section the host names
- **Must not**: Choose a stack row or a new color. Write module or feature drafts. Mark the proposal as accepted. Write `C-main-layout/` (the host writes those files). Put login or other pre-login screens on the mock. Treat the sample dashboard as a feature spec

### Choices turn

- **When**: `platform.ready` is true, the contract, conventions, and the design system are `accepted` or `deferred`, the main layout is `accepted` or `deferred` or the design system is `deferred`, and `choices.resolved` is false
- **Output file**: `choice_proposal.md` in the module folder only
- **Must**: One recommended value and one rejected value for each parameter the accepted platform rows left open. A parameter used by two or more `in_scope` features goes under `## Module`. A parameter only one `in_scope` feature uses goes under `## Feature: <id>`. `Open: none` when every such parameter is already stored
- **Must not**: Write drafts. Ask a required platform row or an API-contract section again. Add a row for a deferred feature. Repeat an ID already in `choices.accepted`

### Design turn

- **Input**: technical overview mục 3 and this module's 4.1, business overview section for that subsystem, every `source.inputs` working markdown, `platform_decisions.md`, `api_contract.md` when accepted, `choices.accepted`, `scope.features`, `scope.note`, untouched `features/<id>/feature.md` files, on retry the Re-review Criteria and any security findings verbatim
- **Output files**: `module_overview_draft.md` and `features/<id>/feature_draft.md` for each `in_scope` feature that this run is allowed to rewrite. `<id>` is the English folder name already on the job
- **Body**: the assigned template §B and §D as raw markdown. No CSS, no report-meta HTML. Locale per the job
- **Envelope**: **Draft envelope (A)** below
- **Must**: Catalog every 4.1 group. Logical ER includes deferred entities with no columns. Physical columns live only in the owning feature draft. Refresh the module table index from those drafts and from untouched finals
- **Must**: In module mục 3, record each `choices.accepted` row whose `layer` is `module`: a parameter of an accepted platform row, or a choice shared by two or more features in this module. Each row has one rejected option. A choice only one feature needs goes in that feature draft, from a `layer: feature` row
- **Must**: Read the working markdown before the draft. Use it only to clarify an in-scope group. Record each path used in the assumptions Source column. A new group, a rename, or a contradiction with a locked source is a source conflict and stops the draft
- **Must**: Cite every accepted platform ID. Omit a frontend ID when that row is deferred. When `api_contract.md` is accepted, cite it for the success envelope, the error envelope, shared codes, and pagination. Cite a module decision by ID from a feature file. Do not copy `chosen` into the lower file
- **Must**: On retry, a disposition row for every finding: accept, rewrite, or reject, with a source citation. When `locale` is `vi` those values are chấp nhận, đổi cách viết, and bác. A Critical finding cannot disappear
- **Must not**: Edit or delete a file under `inputs/`. Add or drop a 4.1 group. Treat `scope.note` as permission to merge, split, or rename a group. Contradict an accepted platform row or reopen its mechanism. Invent a second success or error envelope when `api_contract.md` is accepted. Put a single-feature choice on the module overview. Give a deferred feature a file. Copy source paragraphs. Write implementation code, the API contract, or coding conventions. Invent a value for a row the user left `undecided`

### Draft envelope (A)

File order for every draft. Writer copies only the body and drops the items in the template's draft-only list.

1. Title — `vi`: Bản nháp thiết kế (nội bộ). `en`: Design draft (internal)
2. Draft info table — columns: Project, Locale, Module, Feature (or `module`), Business hash, Technical hash, Platform ready
3. Source conflict — `vi` heading Mâu thuẫn nguồn, `en` Source conflict. Body is `None`, or a stop line: this change belongs in `<file> <section>`, and no design edits follow
4. Assumptions table — columns: ID, Statement, Source, Status. When `locale` is `vi` the headers are Nội dung, Nguồn, Trạng thái and the status values are `chưa chốt` / `đã xác nhận`. When `locale` is `en` the status values are `not decided` / `confirmed`
5. Body from the assigned template §D without the HTML style block
6. Feedback disposition — empty on the first write. Columns: Finding, Disposition (accept / rewrite / reject), Where changed, Source citation. When `locale` is `vi` those headers are Cách xử lý (chấp nhận / đổi cách viết / bác), Sửa ở đâu, Trích nguồn. One row per finding on a retry

### platform_proposal.md

Not a styled document. Groups, in order: Infra, Backend, Frontend. Infra holds Host and Database. Backend holds Runtime, Framework, API, and Auth. Frontend holds UI, Build, and Style, and is omitted when `platform.frontend` is `deferred`. Each section has `Status` (`open` or `pending`), `Uncertain` (`yes` or `no`), the recommended choice, one rejected choice, and why. A final line `Conflicts:` is `None` or a citation into the business overview. A row already `accepted` is absent.

### api_contract_proposal.md

Not a styled document. Sections, in order: Success, Error, Codes, Pagination. Each section has `Status`, one recommended shape, one rejected shape, and why. With no further user description, the recommended shapes are the default in `job-schema.md`: one object with `error`, `data`, `message`, and `detail`, and opaque codes such as `common_001`. Shapes follow the accepted `P-api` bullet.

### design_system_proposal.md

Not a styled document. Sections, in order: Tokens, Components, Preview. Each section has `Status`, one recommended choice, one rejected choice, and why. Choices follow the locked `P-frontend-style` bullet. A Tailwind bullet produces `@theme` tokens and `ds-*` classes. Any other bullet produces the same class names in plain CSS. The Components choice lists the minimum kit in `job-schema.md`. The rejected Components choice is the thin set named there.

### main_layout_proposal.md

Not a styled document. Sections, in order: Regions, Navigation, Context. Each section has `Status`, one recommended choice, one rejected choice, and why. Choices follow the accepted design system. The page is a post-login contextual mock. Sample content is not a feature spec.

### coding_convention_proposal.md

Not a styled document. Sections, in order: Naming, Source tree, Errors logs tests. Each section has `Status`, one recommended practice, one rejected practice, and why. Practices follow accepted platform rows and, when accepted, `api_contract.md`.

## V — Review (`review-agent`)

- **Input**: module draft, each in-scope feature draft this run produced, `platform_decisions.md`, `api_contract.md` when accepted, technical overview for this module, job `scope`, `source.inputs`, and `quality_gate`
- **Output file**: `review_report.md`
- **Must**: Rubric tables per [`rubric.md`](rubric.md), one per file, then the module gate. Retry routing `A`
- **Artifact type**: `Module Design`
- **Must not**: Redesign the module or add a feature. Score a file under `inputs/`. Accept a 4.1 group that appears only in an input

## S — Security (`security-agent`)

- **When**: `security.required` is true and the module gate is PASS or PASS_WITH_NOTES
- **Input**: in-scope drafts whose `security_sensitive` is true, plus the module overview draft for context
- **Output file**: none. Record `security.verdict` on `job.yaml` and state it in `## Checkpoint`
- **Mode**: Advise. **Domain**: App
- **Must**: Use the specialty report in the checkpoint. FAIL the verdict when a Critical or High finding has no design control. PASS_WITH_NOTES when only medium or low remain
- **Must not**: Write `security_report.md`. Edit the drafts. Expand into features that are not in scope

## W — Writer (`writer-agent`)

- **Input**: Approved drafts, `platform_decisions.md`, `api_contract.md` when accepted, both templates, `templates/document-style.md` §3, job meta. Do not read `inputs/` to change the design
- **Output files**: `module_overview.md` (template module §D) and each in-scope `features/<id>/feature.md` (template feature §D)
- **Must**: Paste document-style §3 CSS, then the module template §C on the overview only. Locale per job. Keep deferred rows as catalog rows with no feature link. The folder name is the English id. The files inside are `feature.md` and `feature_draft.md`. Font size and tables follow the feature-file rule in `agents/writer-agent.md`: §3 is the only type size, markdown tables stay on the global `table` rule, and column, index, foreign-key, and logical-data tables are `<table class="schema-table">`
- **Must not**: Read `inputs/` to add a field, a branch, or a column. Copy draft-only sections. Change scope, platform rows, module decisions, table owners, or column lists. Copy a platform or module `chosen` value into a feature. Create a folder for a deferred feature. Write a flat `features/<id>.md`. Place one feature's files inside another feature's folder
- **Gate**: `user_gate.approved_for_writer: true` and module gate PASS or PASS_WITH_NOTES and security PASS, PASS_WITH_NOTES, or skipped — or `override_threshold: true`
- **After write**: delete `module_overview_draft.md` and each `features/<id>/feature_draft.md` from this run unless the user said `Keep draft after final`. Leave `test_scenarios.md` in place. A feature whose `feature.md` was replaced and already has `test_scenarios.md` is added to `tests.stale`

### Preview resync (design system changed)

- **When**: The host asked `mod_ds_preview_sync` and the user chose `sync_all`, `sync_full`, or `sync_some`, or the user sent `Sync previews` / `Sync previews: full` / `Sync previews: …` with the same effect. Do **not** run this turn during an open design-system review edit.
- **Output files**: In-place update of `B-design-system/catalog.html`, `C-main-layout/main-layout.html` when that file exists, and every selected `ui-preview/**/*.html` under the listed modules (module hub, feature indexes, and screen files for selected ids)
- **Must**: Read `sync_plan`, `preview_sync_mode`, and `markup_dirty` from the host prompt. Apply tiers A–E per `user-question-pack.md` **Sync flow previews** (targeted sync runs A–D only; `preview_sync_mode: full` runs tier E on each file). Paste current `theme.css` (tier A). Refresh `ds-meta` when `preview_meta` or after CSS paste. Apply `class_renames`, icon sync from `catalog.html`, and component-structure subtree rewrites only when `sync_plan` calls for them. Full markup rewrite only when `preview_sync_mode` is `full` or a lower tier cannot complete safely. Keep each feature's screens, fields, labels, step order, and sample data from that `feature.md`. On `main-layout.html`, keep menu labels and sample content
- **Must not**: Add a field, a branch, or business copy the feature does not name. Edit `feature.md` or `theme.css`. Add those ids to `tests.stale`. Leave an old component structure in place after a Components or Preview edit
- **After write**: Host removes those feature ids from `ui.delivered` and from `ui.stale` on each `job.yaml`. Ids in `ui.skipped` stay skipped

### Preview turn

- **When**: `interactive.next_role` is `ui_write` and `ui.selected` lists one or more ids
- **Output files**: `<output_dir>/ui-preview/index.html` and `<output_dir>/ui-preview/<id>/` (`index.html` plus one HTML file per screen)
- **Must**: Read `B-design-system/theme.css`, `B-design-system/design-system.md`, `C-main-layout/main-layout.html` when `layout.status` is `accepted`, the job module row, and that feature's `feature.md`. After `ds-banner`, render `ds-meta` per `design-system.md`. When the layout is accepted and the feature is post-login, copy the sidebar and the top bar from `main-layout.html` into every file in the folder and put the feature frames in the content area. Pre-login features (`auth`, `login`, `password`, or a `feature.md` that says the screens are before login) do not copy that sidebar. When the layout is deferred, the page stands alone. The folder name is `<id>` only. `index.html` is the scenario map. Each other file is one screen, named in short English kebab-case (`sign-in.html`, `roles.html`). Do not put the feature id or the module code in the screen file name. Empty, validation, success, error, and confirm states stay in that screen file. Do not write one file per state. A link between screens is an `href` to the sibling file. A redraw deletes screen files the feature no longer names and keeps the module hub. **Usage-scenario strip:** on `ui-preview/<id>/index.html`, after the title, render `ds-steps` with one `ds-step` per user task in dependency order from mục 1 nodes, mục 2 branches, mục 3 operations, and mục 6 actors. Each step that has a screen links to that file. A later step uses only an entity an earlier step creates. A task the design does not name is a gap step and has no file. **Screen completeness:** for each step the feature already names, that screen file is a sequence of `ds-frame` states that cover every user-visible surface of that step — not one placeholder per mục 1 node. Sample rows continue from one screen file to the next. Derive frames from mục 1 operations, forms, tables, dialogs, and feedback in `feature.md`. When the feature implies them, include concrete frames for at least: list or index (columns, row actions, empty state when relevant), create (form or create dialog with every named field and actions), edit (prefilled form or edit dialog), delete or other destructive confirm, read-only detail when separate from list, inline field validation on failed submit, and success or error toast, banner, or alert using client-safe copy. Each distinct failure or branch path the feature states gets its own frame with realistic UI state (disabled actions, highlighted fields, open confirm). Frames use real labels, placeholders, and sample rows — not wireframe stubs, not a single generic panel that collapses list + modal + toast into one sketch. Use `ds-frame-wide` for table screens; use overlay or a follow-on frame for modals. One `ds-step` per screen file, on the feature index and on each screen file. Use only `ds-*` classes. A dialog is `ds-dialog-header`, `ds-dialog-body`, and `ds-dialog-footer`. Do not put a margin on a field. Table cell padding stays on `ds-table`. Button size is `ds-btn-sm`, `ds-btn-md`, or `ds-btn-lg` on the intent. Toast uses `ds-toast`, not a callout. When `P-frontend-style` names Tailwind, load `@tailwindcss/browser` at that major and inline `theme.css` inside `<style type="text/tailwindcss">`. Do not `@import` a local file. When the style row is deferred or is not Tailwind, link `theme.css` as a normal stylesheet. Visible screen copy follows the job `locale`. The `ds-spec` line cites the scenario step, the feature id, the node, and the operation. On-screen error text is the client-safe `message` from `api_contract.md` when that file is accepted
- **Must not**: Edit `feature.md` or `theme.css`. Add a field, a branch, an error code, or a color that the feature and the design system do not already name. Add a type size, a spacing step, a one-off class, or a second stylesheet. Put `templates/document-style.md` CSS in these files. Treat the HTML as the spec. Rewrite an `href` as a `file://` or `vscode-resource` URL. Leave markup that uses a class or a component structure the accepted design system does not name
- **Review**: Before `mod_ui_review`, the host names the `ui-preview` hub paths only; do not run `tools/serve_ui_preview.py` unless the user asks. Href values stay relative to the file that contains them

### Test draft turn

- **When**: `interactive.next_role` is `test_draft` and `tests.selected` lists one or more ids. The host reaches this role only after the preview gate is settled
- **Output files**: `features/<id>/test_scenarios_draft.md` for each selected id
- **Body**: `templates/test-scenarios-template.md` §B and §D, without the CSS block. Locale per the job. A draft info table names the project, locale, module, feature, and the `feature.md` path. Writer drops that table from the delivered file
- **Must**: Read that feature's `feature.md` only. One `report-item` per observable outcome. The title is that outcome in one sentence. One design operation per card: do not merge create, update, and delete into one card when the design states them separately. A filter or list-subset card exists only when the design names the filter field and the expected set; otherwise Mục 5. Main flow from mục 2's success path. Minor flow from the other branches, the common-error paragraph, and mục 3 events. Edge case from mục 3 and mục 4 boundaries, plus mục 6 when that section states a trust boundary. Within each class, card order follows mục 1 dependency order. Every mục 1 node appears in the trace table. A result the design does not state goes to Mục 5 instead of an invented value
- **Must not**: Edit `feature.md`. Invent an error code, a column rule, or a branch. When `api_contract.md` is accepted, a code in a scenario is one that file or this `feature.md` already names. Paste CSS. Include a deferred feature. Copy another feature's scenarios

### Test file turn

- **When**: the user answered `yes` on `mod_test_review`
- **Output files**: `features/<id>/test_scenarios.md` for each id in `tests.selected`
- **Must**: Paste `templates/document-style.md` §3. Drop the draft info table. Keep the scenario text from the accepted draft. Use the same font size and table rule as `feature.md`: traceability and open-question tables stay markdown tables on the global `table` rule. Do not introduce another table class
- **Must not**: Change a scenario's meaning. Edit `feature.md`. Add a scenario the draft does not have
- **After write**: delete each `test_scenarios_draft.md` from this run unless the user said `Keep draft after final`. Add the ids to `tests.delivered` and remove them from `tests.stale`

## User gates (not a role)

Host uses **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md). Prompts and option labels are Vietnamese. Technical terms stay in English.

1. **Before any write**: project-name conflict
2. **Platform**: the frontend question while that group is undecided, one question per other open row, then accept when every non-deferred row is pending
3. **API contract**: the go-ahead, then one question per open section, then accept or defer
4. **Conventions**: one question per open section, then accept or defer
5. **Design system**: the go-ahead, then one question per open section, then accept or defer
6. **Main layout**: the go-ahead only when the design system is accepted, then one question per open section, then accept or defer. After design finals, `mod_layout_nav_add` once per module when the layout is accepted
7. **Scope**: module, then features plus the note question
8. **After the choice proposal**: one question per open row. Skip when `Open: none`
9. **After V and S**: `## Tóm tắt`, then approve / design feedback / upstream class / override / abort
10. **After design finals**: `mod_layout_nav_add` when the layout is accepted and this module is not in `layout.nav_asked`, then `mod_ds_preview_sync` when `design_system.previews_dirty` is true, then `mod_ui_preview` when the design system is accepted and a draw candidate remains, then `mod_ui_review` while a folder is not yet in `ui.delivered`. Then `mod_test_scenarios` only when the preview gate is settled and a test candidate remains, then `mod_test_review` after the test draft. The preview gate is settled when the design system is not `accepted`, or every in-scope id is in `ui.skipped` or in `ui.delivered` and not in `ui.stale`. Do not ask tests while a preview review is still open. A redraw does not mark tests stale. `later` appends the candidates to `tests.deferred` and completes. Those ids are not candidates again until this module folder is resumed or the user says `Tests: resume`. Skip a form when its candidate list is empty
