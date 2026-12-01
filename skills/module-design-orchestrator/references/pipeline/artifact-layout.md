# Artifact layout (SSoT) — Module design phase

Repo root layout: [`artifacts/README.md`](../../../../artifacts/README.md).

The pipeline folder is **`03-modules`** (step 3 of 3). One job is **one module**. Platform decisions and the index are shared by every module of the same `project_name`.

Project identity lives in `project_name`, `customer_name`, and `job_id` **inside** `job.yaml` and `index.yaml`.

## Canonical tree

```text
artifacts/03-modules/
  index.yaml                         # module list
  platform_decisions.md              # shared contract — accepted
  coding_conventions.md              # code style. This pipeline does not read or score it
  platform_proposal.md               # only while the four required rows are not accepted
  M01-auth-rbac/
    job.yaml
    choice_proposal.md               # A — open parameters; kept after delivery
    module_overview_draft.md         # A — delete after the final is written
    module_overview.md               # W — technology for this module
    review_report.md                 # V — latest score
    security_report.md               # S — when a feature is security_sensitive
    upstream_change_request.md       # only when feedback changes a source
    features/
      auth/                          # folder name is the English id
        feature_draft.md             # A — delete after the final is written
        feature.md                   # W
      permission/                    # only when in_scope
        feature_draft.md
        feature.md
```

`<id>` is a short English capability name (`auth`, `permission`), per [`job-schema.md`](job-schema.md) section Feature id. One folder per feature. The files inside are always `feature.md` and `feature_draft.md`. Do not write `features/auth.md` and do not transliterate the mục 4.1 label (`features/xac-thuc/`).

A `deferred` feature has no folder. Sources live outside this folder: `artifacts/01-business-discovery/business_overview.md`, `artifacts/02-technical-overview/technical_overview.md`.

## Manifest

| | |
|---|---|
| **Contents** | Same schema as the chat block `## ModuleDesignJob` ([`job-schema.md`](job-schema.md)) |
| **Created** | After the user locks the module and its features |
| **Updated** | After **every** checkpoint, including the `status` row on `index.yaml` |
| **Resume** | Read `job.yaml` in `Output dir` plus fresh hashes of both sources |
| **Other project** | `index.yaml` has a different `project_name` — ask archive or overwrite of all of `artifacts/03-modules/` |

After the disk sync, the checkpoint includes:

`Updated: artifacts/03-modules/<Mxx>-<slug>/job.yaml`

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
| Job **completed** | **Delete** drafts when the finals exist and the user did not say `Keep draft after final` |

## Files that stay

- `artifacts/03-modules/index.yaml`
- `artifacts/03-modules/platform_decisions.md` once it has an accepted row
- `artifacts/03-modules/coding_conventions.md` — this pipeline does not recreate or delete it
- The module `job.yaml`
- `review_report.md` — the last review
- `choice_proposal.md` — the last parameter proposal
- `module_overview.md` and `features/<id>/feature.md` — after W
- `security_report.md` if S ran
- `upstream_change_request.md` if it was issued

## Pass paths, not a styled copy

The host gives A, V, S, and W **paths**. Do not paste a CSS-styled final into the prompt.
