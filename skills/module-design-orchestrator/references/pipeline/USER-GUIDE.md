# Guide: module-design-orchestrator

## When to use it

`technical_overview.md` exists (technical overview job `completed`) and you need the design of **one module**: the module overview, plus a detail file for each capability group you choose.

If the technical overview does not exist yet, run `@technical-overview-orchestrator` first.

A **feature** is one group in that module's mục 4.1. A node inside the group (for example login inside authentication) stays in that feature file. It is not its own file.

## Templates and artifacts

- Overview: [`templates/module-overview-template.md`](../../../../templates/module-overview-template.md)
- Feature: [`templates/feature-design-template.md`](../../../../templates/feature-design-template.md)
- Test scenarios: [`templates/test-scenarios-template.md`](../../../../templates/test-scenarios-template.md). Written last, only after the flow preview is accepted or skipped and you accept the test question
- Base CSS: [`templates/document-style.md`](../../../../templates/document-style.md) §3. The overview also uses §C of the module template
- Language of module and feature drafts comes from the technical overview job (`locale`, default Vietnamese). `platform_decisions.md`, `api_contract.md`, `coding_conventions.md`, and `B-design-system/design-system.md` are always English. Screen copy in the flow preview follows `locale`
- Optional module documents: drop `.docx`, `.xlsx`, `.csv`, or `.md` in `artifacts/03-modules/inputs/` or in `<module>/inputs/` before design. The skill renames each file to snake_case (`a_b.xlsx`), extracts a working `.md`, and refreshes it when the original changes. PDF and PPTX stay in the folder and are not read. Detail: [`artifact-layout.md`](artifact-layout.md), section Inputs
- Folder tree: [`artifact-layout.md`](artifact-layout.md)

## How to invoke

```text
@module-design-orchestrator
Use module-design-orchestrator.
Execution mode: interactive
Technical overview: artifacts/02-technical-overview/technical_overview.md
Output dir: artifacts/03-modules
```

Or `@orchestrator` + `Pipeline: ModuleDesign`.

## Draft and delivery

- **Draft**: markdown and mermaid for review. Do not send it out.
- **Delivery**: `module_overview.md` and `features/<id>/feature.md`, after the module gate passes and you approve. `<id>` is an English folder (`features/auth/`), not the mục 4.1 label.
- **Test scenarios**: `features/<id>/test_scenarios.md`, last, after the flow preview is accepted or skipped and you accept the test question. The draft is `test_scenarios_draft.md` and has no CSS. Each card is one observable outcome from that `feature.md`, classed as main flow, minor flow, or edge case.
- After the delivery is written, the skill **deletes drafts** unless you say `Keep draft after final`.
- **`platform_decisions.md`**: the shared stack, grouped Infra, Backend, and Frontend. Infra is the host and the database. Backend is the runtime, the framework, the API style, and auth. Frontend is the UI framework, the build tool, and the style tool. A project with no UI can skip the frontend group. You confirm the file before it is locked. Shared integration bullets (id type, time) can be added one at a time after you accept that bullet. Locked once, reused by every module.
- **`api_contract.md`**: the JSON contract between backend and frontend. With no further description the body is `error`, `data`, `message`, and `detail`. Success sets `error` to null and `message` to `success`. An error uses an opaque code such as `auth_001` or `common_001`, not a descriptive token such as `auth.validation_failed`. You confirm the file, or defer it and still design modules. Review does not score it.
- **`coding_conventions.md`**: project-wide code style. You confirm the file, or defer it and still design modules. Review does not score it.
- **`B-design-system/`**: shared tokens and `ds-*` components for the flow preview and for the later UI. It follows `P-frontend-style`. The kit covers a logo, color roles, a type scale, button sizes, form controls, a dialog with header, body, and footer, toast separate from callout, table cell spacing, pagination, and a short icon set. Spacing has four steps. `catalog.html` shows every variant. Tailwind CSS keeps that version's utilities inside the components. You confirm the files, or defer them and still design modules. Review does not score them. A missing piece is an edit of the components section, not a new question.
- **`C-main-layout/`**: the post-login contextual mock, asked only after the design system is accepted. `main-layout.html` is the page you review: sidebar, top bar, and a main area with sample numbers and rows. That sample is context, not a feature spec. Screens before login are not on this page. You confirm the mock, or defer it and still design modules. Review does not score it. A deferred design system skips this step.
- **Flow preview**: `ui-preview/<id>/` after a feature is locked, when the design system is accepted. `index.html` opens with a usage-scenario strip in dependency order and links to one HTML file per screen. Each screen file holds that screen's states (list, forms, dialogs, confirms, toasts, errors) in concrete detail. Sample data continues from one screen to the next. A step the design does not name is marked as a gap and has no file. When the main layout is accepted, each page after login keeps that sidebar and top bar and draws the feature in the content area. The feature file stays the spec. The product UI is built later on the locked stack and uses the same tokens and component names. While you are still editing the design system, only `catalog.html` and `main-layout.html` update; feature previews stay on the previous kit until you **chốt** the design system and the form asks whether to sync those folders. You can sync all (targeted — only the layers that changed, such as CSS, class renames, or affected component blocks), pick features, run full markup sync when you want every page aligned like the catalog, or keep HTML and review later. Open `<module>/ui-preview/index.html` and each feature hub under `ui-preview/<id>/` in a browser. The agent does not start a preview server; use local HTTP (e.g. `python tools/serve_ui_preview.py <module>/ui-preview`) only when you need to follow links between screens. The HTML preview inside Cursor returns not found when a link opens another HTML file.
- A feature you do not select has no folder. The overview still names that feature's entities, with no columns and no technology decision.

## Output

```text
artifacts/03-modules/
  index.yaml
  inputs/                  # optional shared documents
  A-foundation/
    platform_decisions.md
    platform_proposal.md            # kept through review; deleted when the stack is confirmed
    api_contract.md
    api_contract_proposal.md        # kept through review; deleted when the contract is accepted or deferred
    coding_conventions.md
    coding_convention_proposal.md   # kept through review; deleted when conventions are accepted or deferred
  B-design-system/
    design_system_proposal.md       # kept through review; deleted when the design system is accepted or deferred
    design-system.md
    theme.css
    catalog.html
  C-main-layout/
    main_layout_proposal.md         # kept through review; deleted when the layout is accepted or deferred
    main-layout.md
    main-layout.html                # post-login contextual mock
  M01-auth-rbac/
    inputs/                  # optional documents for this module
    job.yaml
    module_overview.md
    ui-preview/
      index.html
      auth/                        # after you accept the flow-preview question
        index.html
        sign-in.html               # one file per screen; states stay in that file
    features/
      auth/
        feature.md
        test_scenarios.md          # last, after the preview is accepted or skipped
      permission/
        feature.md
```

`module_overview.md` records how this module applies the platform, and choices shared by two or more features in the module. `features/auth/feature.md` records the flow, contract, and schema of that group only. Naming rules: [`job-schema.md`](job-schema.md) section Feature id. Authentication → `auth`, permissions → `permission`.

## Resume

```text
@module-design-orchestrator
Use module-design-orchestrator.
Output dir: artifacts/03-modules/M01-auth-rbac
Resume from job.yaml.
```

To continue a project gate before any module is chosen, use `Output dir: artifacts/03-modules` and `Resume from index.yaml.`

The skill recomputes the SHA-256 of the business overview and the technical overview, and refreshes each `inputs/` folder that exists. If an overview hash changed, it rewrites only the changed features, then scores again. If only an extracted `.md` changed, it asks which features to rewrite.

To add a feature to a module that already has a delivery: `Add features: <mục 4.1 group name>`. Existing feature files stay.

## Flow

AskQuestion — [`user-question-pack.md`](user-question-pack.md). The form is Vietnamese. Technical terms (module, feature, runtime, API, auth, ER, gate) stay in English.

1. If the platform is not locked: agent A proposes the stack in three groups. Infra: host and database. Backend: runtime, framework, API style, and auth. Frontend: UI framework, build tool, and style tool. The form also asks whether the project has a frontend. Không có frontend skips those three rows. Each other row offers the recommendation, the other option, or Other with one value you type. Other rewrites that row only, at most 6 times. When every required row has a value, the host writes `platform_decisions.md` and asks if you are satisfied. Other on that question edits one bullet, at most 6 times. Yes locks the file. Those rows are not asked again inside a feature. A file that already locked runtime, database, API style, and auth keeps those four and only asks the rows that are missing.
2. The next question asks whether to define the API contract. If you say yes, agent A proposes the success body, the error body, shared error codes, and pagination. With no further description the body is `error`, `data`, `message`, and `detail`, success uses `message` `success` with `error` null, and a failure uses `auth_001` or `common_001` instead of a descriptive code. When every section has a value, the host writes `api_contract.md` and asks if you are satisfied. You confirm, edit one section, defer, or stop. Để sau does not block design. Review does not score this file.
3. The next question asks whether to define coding conventions. If you say yes, agent A proposes naming, source tree, and errors, logs, tests. The errors section follows the API contract and does not invent a second envelope. When every section has a value, the host writes `coding_conventions.md` and asks if you are satisfied. You confirm, edit one section, defer, or stop. Để sau does not block design. Review does not score this file.
4. The next question asks whether to define the UI design system. If you say yes, agent A proposes tokens, the component kit, and the preview rule from `P-frontend-style`. The kit includes a logo, type scale, button sizes, a dialog with header, body, and footer, and four spacing steps. The catalog shows every variant. Tailwind keeps that major's utility classes inside `ds-*` components. You confirm, edit one section, defer, or stop. Để sau does not block module design. It does skip the HTML preview and the main layout. Review does not score these files.
5. When the design system is accepted, the next question asks whether to draw the main layout. If you say yes, agent A proposes the sidebar, the top bar, and the context rule. The host writes `main-layout.html`, a mock of the app after login with sample content in the main area. You confirm, edit one section (`regions`, `navigation`, or `context`), defer, or stop. Để sau does not block module design. Review does not score this page. Menu labels here are examples. After a module is locked, you are asked once whether to add that module to the menu.
6. The agent recommends one module whose dependencies are already done, then you pick the module on the form. You can pick a different row.
7. The agent shows how that module's mục 4.1 groups break into features (name, English id, nodes inside each group). You choose which features to design now. A feature you do not select is deferred. The note question is emphasis for this run. A note that merges, splits, or renames a group stops the job so the technical overview can change.
8. Agent A lists parameters those rows left open (for example access lifetime, or how many failed logins lock the account). You pick the recommendation, the other option, or leave it undecided. A value shared by two features is stored once on the module overview. A value only one feature uses is stored in that feature. Drafts cite the ID and do not copy the value. If nothing is open, this step is skipped.
9. Agent A reads any working markdown in `inputs/`, then writes the overview draft and a draft for each selected feature. Those notes can fill in fields and rules for a group you already selected. They do not add a capability group.
10. Agent V scores each file. Below 75, any dimension below 60, or a Critical: A revises, at most 2 consecutive FAILs.
11. Identity and access features (authentication, login, session, password, permissions): agent S reviews before you see the draft.
12. You read a short summary (scores, findings, decisions already stored), then approve, send design feedback, or ask for a source change.
13. Design feedback sends A back to revise the row that owns the decision, then V scores again. It does not copy that value into a second file.
14. A wrong capability group stops the job. Update the technical overview, then resume. A wrong module or a wrong business fact updates the business overview first. A different stack row is `Adjust platform`, which asks the platform again, clears the parameter choices that hung off it, and proposes the API contract, coding conventions, the design system, and the main layout again when those were already accepted.
15. When you approve, Writer writes the design files. If the main layout is accepted, the same reply asks once whether to add this module to the menu. If the design system is accepted and a selected feature has no flow preview, the same reply asks whether to draw it. Skip records those features. If the design system was deferred, the reply asks about test cases instead.
16. Yes writes the folder `ui-preview/<id>/` from the locked feature, using `ds-*` only. `index.html` lists the usage scenarios in dependency order and links to one file per screen. States of a screen stay in that file. When the main layout is accepted, each page after login keeps that sidebar and top bar. Open `<module>/ui-preview/<id>/index.html` in a browser. Use local HTTP only when you need to follow links between screen files. The HTML preview inside Cursor returns not found when a link opens another HTML file. You accept the folder when the order, the screens, and the sample data match the feature, and when every page strictly follows the current design system (only current `ds-*` classes and component structure, no extra style). You ask for a redraw when the order is wrong, a screen is missing, the sample data does not continue, a frame is too sketchy, or the page drifts from the design system. You send a missing step or a wrong business flow back to the feature file. Redraw stops after 6 rounds and replaces the folder.
17. Test cases are the last step. The reply asks only after you accept the preview, you skip drawing, or the design system was deferred. It does not ask while a preview is still open. A redraw that only changes HTML does not mark the test file stale. A wrong business flow goes back to the feature file. The test question waits until that file is written again and the new preview is accepted or skipped. Để sau records those features on the module job and completes the module. It asks again when you resume that module folder, or when you say `Tests: resume`. It does not ask again on the turn you chose Để sau, and it does not ask when you start another module.
18. Yes writes `test_scenarios_draft.md` with no CSS. Each card is one outcome and one operation from the locked `feature.md`, classed as main flow, minor flow, or edge case. You accept the draft, or send a revision that names the feature id. Revisions stop after 6 rounds.
19. Writer then writes `test_scenarios.md`. When nothing is left to ask, the reply names one module that is still not done. That module is a new job.
20. After you lock the platform, the API contract, coding conventions, the design system, the main layout, or a module's design, the same reply lists any other locked file that still states a different value for the same ID. Each layer offers Sửa ngay, Để sau, or Giữ nguyên, then Làm các mục vừa chọn or Đầu ra đã đúng. Sửa ngay reopens that layer's existing gate, one layer at a time, upper layer first. A module that is not the current job waits until you resume its folder. A module that has no design yet is only named. The loop stops after three rounds, or when you choose đầu ra đã đúng. Test files are not a reason to scan again.

## Roles

| Role | Output |
|------|--------|
| A | `platform_proposal.md`, `api_contract_proposal.md`, `coding_convention_proposal.md`, `design_system_proposal.md`, `main_layout_proposal.md`, `choice_proposal.md`, or the drafts |
| V | `review_report.md` |
| S | Checkpoint verdict on `job.yaml` when a feature touches identity or access. No file |
| W | `module_overview.md`, `features/<id>/feature.md`. After you accept the flow preview: `ui-preview/<id>/`. After you accept the test question: `test_scenarios_draft.md`, then `test_scenarios.md` |

## After each step

Every reply ends with **Bước tiếp theo**. It names the next step and either points at the form or gives the exact message to send. A step that needs no choice still waits for that message, because this skill does not continue on its own.

```text
@module-design-orchestrator
Use module-design-orchestrator.
Output dir: artifacts/03-modules/M01-auth-rbac
Resume from job.yaml.
```

Replace the output dir with the module folder named in the checkpoint.

## Next step

This skill is step 3 of 3. It runs only after business discovery and the technical overview are both `completed`. When the module delivery is `completed`, the skill stops. A locked feature that still has no `test_scenarios.md`, and was not skipped or deferred, is asked before that stop only after its preview is accepted or skipped, or the design system was deferred. A feature you left for later is asked when you resume that module folder or say `Tests: resume`. If the preview is still open, that question comes first. The next module is a new job of this same skill. An earlier stage reopens only when you ask to change that source, or when you choose Sửa ngay for that layer on the consistency form.

## Scratch scripts

A script the agent writes for a single edit lives in `tools/_scratch/` and is removed in the same turn it succeeds, including the bytecode that run created. A failed script stays until the corrected run succeeds. `tools/serve_ui_preview.py`, `tools/convert_md_to_docx.py`, `tools/extract_inputs.py`, and the setup scripts stay. Anything under `artifacts/` stays. If a new script should be kept for a later run, the agent asks first.

## Setup

`scripts/setup.ps1` or `setup.sh` (run once more so the new skill is symlinked).
