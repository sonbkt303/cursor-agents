# Artifact layout (SSoT) — Module design phase

Repo root layout: [`artifacts/README.md`](../../../../artifacts/README.md).

The pipeline folder is **`03-modules`** (step 3 of 3). Platform decisions, the API contract, coding conventions, the UI design system, the post-login main layout, and the index are shared by every module of the same `project_name`. One job is **one module**, created after those project gates.

Gate folders use a letter prefix so they sort before `Mxx-` module folders and stay distinct from pipeline steps `01`–`03`. `A-foundation/` holds the stack, the API contract, and coding conventions. `B-design-system/` and `C-main-layout/` follow. A proposal sits in the same folder as the file it becomes. Security records `security.verdict` on the module `job.yaml` and does not write a file.

Project identity lives in `project_name`, `customer_name`, and `job_id` **inside** `job.yaml` and `index.yaml`.

## Canonical tree

```text
artifacts/03-modules/
  index.yaml                         # project gates, consistency, module list
  upstream_change_request.md         # only when a project gate contradicts a source, before a module folder exists
  A-foundation/
    platform_decisions.md            # bullets. Review copy, then locked when platform.ready is true
    platform_proposal.md             # kept through review; deleted when platform.ready becomes true
    api_contract.md                  # review copy, then accepted or deferred. Review does not score it
    api_contract_proposal.md         # kept through review; deleted when the contract is accepted or deferred
    coding_conventions.md            # review copy, then accepted or deferred. Review does not score it
    coding_convention_proposal.md    # kept through review; deleted when conventions are accepted or deferred
  B-design-system/
    design_system_proposal.md        # kept through review; deleted when the design system is accepted or deferred
    design-system.md                 # tokens, minimum component kit, preview rule. Review does not score it
    theme.css                        # the only visual source. Follows P-frontend-style
    catalog.html                     # every kit variant, including dialog regions and button sizes
  C-main-layout/
    main_layout_proposal.md          # kept through review; deleted when the layout is accepted or deferred
    main-layout.md                   # regions, illustrative menu, context rule. Review does not score it
    main-layout.html                 # post-login contextual mock. Sample content is not a feature spec
  M01-auth-rbac/
    job.yaml                         # includes security.verdict when S ran. No security_report.md
    choice_proposal.md               # A — open parameters; kept after delivery
    module_overview_draft.md         # A — delete after the final is written
    module_overview.md               # W — technology for this module
    review_report.md                 # V — latest score
    upstream_change_request.md       # only when feedback changes a source
    ui-preview/
      index.html                     # module hub, after the user asks for a flow preview
      auth/                          # one folder per selected feature id
        index.html                   # scenario map; links to the screen files
        sign-in.html                 # one file per screen; states stay in that file
    features/
      auth/                          # folder name is the English id
        feature_draft.md             # A — delete after the final is written
        feature.md                   # W — design
        test_scenarios_draft.md      # W — after the user asks for test cases; delete after the test file
        test_scenarios.md            # W — after the user accepts the draft
      permission/                    # only when in_scope
        feature_draft.md
        feature.md
```

`<id>` is a short English capability name (`auth`, `permission`), per [`job-schema.md`](job-schema.md) section Feature id. One folder per feature. The design files inside are `feature.md` and `feature_draft.md`. After the test question is accepted, the same folder also holds `test_scenarios.md` and, until delivery, `test_scenarios_draft.md`. Do not write `features/auth.md` and do not transliterate the mục 4.1 label (`features/xac-thuc/`).

A `deferred` feature has no folder. Sources live outside this folder: `artifacts/01-business-discovery/business_overview.md`, `artifacts/02-technical-overview/technical_overview.md`.

## Manifest

| | |
|---|---|
| **Contents** | Same schema as the chat block `## ModuleDesignJob` ([`job-schema.md`](job-schema.md)) |
| **Created** | After platform is ready, the API contract and conventions are accepted or deferred, and the user locks the module and its features |
| **Updated** | After **every** checkpoint once the job exists. Project gates update `index.yaml` before that |
| **Resume** | `artifacts/03-modules` reads `index.yaml`. A module dir reads `job.yaml`. Recompute both source hashes |
| **Other project** | `index.yaml` has a different `project_name` — ask archive or overwrite of all of `artifacts/03-modules/` |

After the disk sync, the checkpoint includes:

`Updated: artifacts/03-modules/index.yaml`. After the module job exists, also `artifacts/03-modules/<Mxx>-<slug>/job.yaml`

## Paths in the job

`output_dir` = `artifacts/03-modules/<Mxx>-<slug>`. `<Mxx>` and `<slug>` come from mục 3 of the technical overview. Do not invent a new code.

## Why a draft exists

| Stage | Why the draft is needed |
|-------|-------------------------|
| **A → V** | Review scores markdown and mermaid, not a file that already has CSS |
| **V → W** | Writer applies style from the template |
| **Feedback** | Edit the draft, then run V again |

## Draft lifecycle

```text
[No draft] → A writes module_overview_draft.md and features/<id>/feature_draft.md for each in_scope feature
  → V, (S when required), user approves, W
  → status: completed + final files
  → DELETE every *_draft.md unless the user keeps them
```

| Event | Draft |
|-------|--------|
| A source hash changes | Keep `features/<id>/feature.md` files that are not in `stale.changed_features`. Rewrite drafts of the changed features and refresh the ER index on the overview |
| User adds a feature | Create a new `features/<id>/feature_draft.md`. Do not overwrite an existing `features/<id>/feature.md` unless the user includes that feature in this revision |
| User sends design feedback | Overwrite the matching draft, then V runs again |
| Feedback changes a source | Do not edit drafts. Write `upstream_change_request.md` and stop |
| Job **completed** | **Delete** design drafts when the design finals exist, and delete test drafts when `test_scenarios.md` exists, unless the user said `Keep draft after final` |

## Proposal lifecycle

A proposal stays next to the review copy. The host does not delete it when that copy is written. The host deletes it in the same turn the step becomes final. A missing file is a no-op.

| Step | Final | Delete |
|------|--------|--------|
| Platform | `platform.ready` becomes true | `A-foundation/platform_proposal.md` |
| API contract | `contract.status` is `accepted` or `deferred` | `A-foundation/api_contract_proposal.md` |
| Coding conventions | `conventions.status` is `accepted` or `deferred` | `A-foundation/coding_convention_proposal.md` |
| Design system | `design_system.status` is `accepted` or `deferred` | `B-design-system/design_system_proposal.md` |
| Main layout | `layout.status` is `accepted` or `deferred` | `C-main-layout/main_layout_proposal.md` |

A go-ahead `defer` that records `deferred` before a proposal exists has nothing to delete. A review `yes` or `defer` deletes the proposal that is still on disk. `choice_proposal.md` stays. It is the parameter record for that module, not a file a later final replaces. `_example/` may keep proposal files so the shape is visible. A running job does not.

## Scratch scripts

A script written only to apply one edit in the current turn is scratch. The host and every delegated agent write it under `tools/_scratch/` only. `tools/_scratch/README.md` is the folder note and stays.

Delete that script in the same turn it exits successfully. Delete the `__pycache__` directory and any `.pyc` that run created. A script that fails stays in `tools/_scratch/` until a corrected run exits successfully, then delete it the same way. Do not keep it until the module status is `completed`.

Leave every file that was already on disk at the start of the turn. These stay for every run: `tools/serve_ui_preview.py`, `tools/convert_md_to_docx.py`, `scripts/setup.ps1`, `scripts/setup.sh`, and every file under `artifacts/`. A script a later run will call is written with a stable name directly under `tools/` and is not scratch. When reuse is unclear, ask before writing it outside `tools/_scratch/` and before deleting it.

## Files that stay

- `artifacts/03-modules/index.yaml`
- `artifacts/03-modules/A-foundation/platform_decisions.md` from the review copy onward. The host deletes `platform_proposal.md` when `platform.ready` becomes true
- `artifacts/03-modules/A-foundation/api_contract.md` from the review copy onward. The host deletes `api_contract_proposal.md` when the contract is `accepted` or `deferred`. Review does not score either file
- `artifacts/03-modules/A-foundation/coding_conventions.md` from the review copy onward. The host deletes `coding_convention_proposal.md` when conventions are `accepted` or `deferred`. Review does not score either file
- `artifacts/03-modules/B-design-system/` from the review copy onward. The host deletes `design_system_proposal.md` when the design system is `accepted` or `deferred`. Review does not score it
- `artifacts/03-modules/C-main-layout/` from the review copy onward. The host deletes `main_layout_proposal.md` when the layout is `accepted` or `deferred`. Review does not score it. A deferred design system does not create this folder
- `ui-preview/` after the user accepts the flow preview. Open it with `python tools/serve_ui_preview.py <module>/ui-preview`. The editor HTML preview does not follow links between these files
- The module `job.yaml`
- `index.yaml` `consistency` — open breaks, kept pairs, and a handoff to another module. Noted modules have no folder
- `review_report.md` — the last review
- `choice_proposal.md` — the last parameter proposal
- `module_overview.md` and `features/<id>/feature.md` — after design W
- `features/<id>/test_scenarios.md` — last, after the preview is accepted or skipped and the user accepts the test draft
- `upstream_change_request.md` if it was issued

## Pass paths, not a styled copy

The host gives A, V, S, and W **paths**. Do not paste a CSS-styled final into the prompt.
