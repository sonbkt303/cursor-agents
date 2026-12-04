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
  inputs/                            # optional. Shared originals. manifest.yaml is generated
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
    inputs/                          # optional. Originals, extracted markdown, manifest.yaml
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

A `deferred` feature has no folder. Locked sources live outside this folder: `artifacts/01-business-discovery/business_overview.md`, `artifacts/02-technical-overview/technical_overview.md`.

## Inputs

Optional documents the user drops in before design. The host does not create the folder and does not ask whether it exists. A missing folder is a no-op.

`artifacts/03-modules/inputs/` is shared by every module. `artifacts/03-modules/<Mxx>-<slug>/inputs/` belongs to that module. The same rules apply to both. Do not copy a shared file into a module folder.

The user owns every original. The pipeline does not change its bytes and does not delete it. `tools/extract_inputs.py` renames each file to snake_case, then writes `manifest.yaml` and the working markdown.

Every file except `manifest.yaml` and a name that starts with `.` is renamed before extraction. `A B.xlsx` and `a-b.xlsx` both become `a_b.xlsx`. The extension stays and is lowercased. Spaces, hyphens, and other separators become `_`. A capital run before a lowercase word is split (`XMLParser` becomes `xml_parser`). Accented letters fold to ASCII and `đ` becomes `d`. A name that is already snake_case stays. The tool updates `source` on an extracted markdown to the new original name, and it updates the matching manifest names. That rename is not a hand edit when the working body is unchanged. Two files that would share one snake_case name are left unchanged and the tool exits 2. Agents do not rename or edit a file under `inputs/` themselves.

| Original | Working markdown |
|----------|------------------|
| `.md` with no `source` front matter | That file (`native`) |
| `.docx` | Same stem. Headings, paragraphs, lists, and tables. An image becomes the line `Image omitted.` Comments, tracked changes, text boxes, headers, and footers are omitted |
| `.xlsx` | Same stem. One `##` section per sheet that has values. The first non-empty row is the header. Cells are cached values. A formula with no cached value is blank, and the section counts those cells |
| `.csv` | Same stem. One table. UTF-8, then cp1258 if UTF-8 fails |
| PDF, PPTX, image, `.doc`, `.xls` | None. `extract_status: skipped`. Not design input |

An extracted file starts with `source` and `source_sha256`. The manifest stores `extracted_sha256` of the working file. Extraction copies text and tables. It does not summarize and it does not add a requirement.

The host runs `python tools/extract_inputs.py <inputs-dir>` for each directory that exists, at start and on resume, before comparing hashes and before a design draft.

| Exit | Host |
|------|------|
| 0 | Copy each `ok` or `native` row into `source.inputs`: `path`, `original`, `kind`, `source_sha256`, `working_sha256` |
| 2 | Ask `mod_inputs_conflict`. Do not delete a file in `inputs/`. Do not start A |
| 3 | Report the manifest `error`. Keep the previous working file. Do not start A |
| 4 | Ask `mod_inputs_hand_edit`, then run the tool again with `--decide keep` or `--decide regenerate` |

`--decide` applies only while the original hash is unchanged. A changed original is extracted again and overwrites the working markdown. Agents read working markdown only. Writer does not read `inputs/` to change a locked design. Review does not score `inputs/`.

A working markdown clarifies an in-scope 4.1 group: fields, rules, labels, sample values. It does not add, drop, or rename a group. It loses to the business overview, the technical overview, platform decisions, the API contract, coding conventions, the design system, and the main layout. That contradiction is a source conflict. Cite the working path. Do not copy a paragraph into a draft.

A `working_sha256` change is stale. The question and the rewrite are in [`interactive-mode.md`](interactive-mode.md), section Stale source.

## Manifest

| | |
|---|---|
| **Contents** | Same schema as the chat block `## ModuleDesignJob` ([`job-schema.md`](job-schema.md)) |
| **Created** | After platform is ready, the API contract and conventions are accepted or deferred, and the user locks the module and its features |
| **Updated** | After **every** checkpoint once the job exists. Project gates update `index.yaml` before that |
| **Resume** | `artifacts/03-modules` reads `index.yaml`. A module dir reads `job.yaml`. Recompute both source hashes and run `extract_inputs.py` on each `inputs/` that exists |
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
| A source hash changes | Keep `features/<id>/feature.md` files that are not in `stale.changed_features`. Rewrite drafts of the changed features and refresh the ER index on the overview. An inputs `working_sha256` change fills that list from `mod_inputs_stale` when the overview hashes are unchanged |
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

Leave every file that was already on disk at the start of the turn. These stay for every run: `tools/serve_ui_preview.py`, `tools/convert_md_to_docx.py`, `tools/extract_inputs.py`, `scripts/setup.ps1`, `scripts/setup.sh`, and every file under `artifacts/`. A script a later run will call is written with a stable name directly under `tools/` and is not scratch. When reuse is unclear, ask before writing it outside `tools/_scratch/` and before deleting it.

## Files that stay

- `artifacts/03-modules/index.yaml`
- `artifacts/03-modules/A-foundation/platform_decisions.md` from the review copy onward. The host deletes `platform_proposal.md` when `platform.ready` becomes true
- `artifacts/03-modules/A-foundation/api_contract.md` from the review copy onward. The host deletes `api_contract_proposal.md` when the contract is `accepted` or `deferred`. Review does not score either file
- `artifacts/03-modules/A-foundation/coding_conventions.md` from the review copy onward. The host deletes `coding_convention_proposal.md` when conventions are `accepted` or `deferred`. Review does not score either file
- `artifacts/03-modules/B-design-system/` from the review copy onward. The host deletes `design_system_proposal.md` when the design system is `accepted` or `deferred`. Review does not score it
- `artifacts/03-modules/C-main-layout/` from the review copy onward. The host deletes `main_layout_proposal.md` when the layout is `accepted` or `deferred`. Review does not score it. A deferred design system does not create this folder
- `ui-preview/` after the user accepts the flow preview. Review in a browser (hub paths under `ui-preview/`). Optional local HTTP: `python tools/serve_ui_preview.py <module>/ui-preview`. The editor HTML preview does not follow links between these files
- The module `job.yaml`
- `index.yaml` `consistency` — open breaks, kept pairs, and a handoff to another module. Noted modules have no folder
- `review_report.md` — the last review
- `choice_proposal.md` — the last parameter proposal
- `module_overview.md` and `features/<id>/feature.md` — after design W
- `features/<id>/test_scenarios.md` — last, after the preview is accepted or skipped and the user accepts the test draft
- `upstream_change_request.md` if it was issued
- `inputs/` when the user created it: originals, extracted markdown, and `manifest.yaml`. Draft cleanup does not delete this folder

## Pass paths, not a styled copy

The host gives A, V, S, and W **paths**. Do not paste a CSS-styled final into the prompt.
