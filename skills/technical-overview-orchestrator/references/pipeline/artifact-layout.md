# Artifact layout (SSoT) — Technical overview phase

Repo root layout: [`artifacts/README.md`](../../../../artifacts/README.md).

The pipeline folder is **`02-technical-overview`** (step 2 of 3) and the **file names are fixed**. Do not add a subfolder per project or `job_id`.

Project identity (`project_name`, `customer_name`, `job_id`) lives **only** in `job.yaml`.

## Canonical tree

```text
artifacts/02-technical-overview/
  job.yaml                      # manifest — TechnicalOverviewJob
  technical_overview_draft.md   # P — only while drafting or revising
  review_report.md              # V — latest score
  decisions.md                  # accepted decisions (kept across updates)
  technical_overview.md         # W — delivery
```

The business source lives outside this folder: `artifacts/01-business-discovery/business_overview.md`.

## Manifest `job.yaml`

| | |
|---|---|
| **Contents** | Same schema as the chat block `## TechnicalOverviewJob` ([`job-schema.md`](job-schema.md)) |
| **Created** | After preconditions — write `job.yaml` **before** role P |
| **Updated** | After **every** checkpoint |
| **Resume** | Read `job.yaml` plus a fresh hash of the business overview |
| **New job** | A different `project_name` — ask archive or overwrite. Archiving is the user copying the folder aside. This skill does not create `artifacts/02-technical-overview/<slug>/` |

After the disk sync, the checkpoint includes:

`Updated: artifacts/02-technical-overview/job.yaml`

## Paths in the job

```yaml
artifacts:
  job: "artifacts/02-technical-overview/job.yaml"
  technical_overview_draft: "artifacts/02-technical-overview/technical_overview_draft.md"
  review_report: "artifacts/02-technical-overview/review_report.md"
  decisions: "artifacts/02-technical-overview/decisions.md"
  technical_overview: "artifacts/02-technical-overview/technical_overview.md"
```

`output_dir` is always `artifacts/02-technical-overview`.

## Why a draft exists

| Stage | Why the draft is needed |
|-------|-------------------------|
| **P → V** | Review scores markdown and mermaid, not a file that already has CSS |
| **V → W** | Writer applies style from the template; the draft is easy to compare |
| **Feedback** | Edit the draft, then run V again |

The draft does not replace `decisions.md` or `review_report.md`.

## Draft lifecycle

```text
[No draft] → P writes technical_overview_draft.md
  → V, user approves, W
  → status: completed + technical_overview.md
  → DELETE technical_overview_draft.md unless the user keeps it
```

| Event | Draft |
|-------|--------|
| Business overview hash changes | Keep modules that did not change; rewrite modules in `stale.changed_sections` |
| User feedback | Overwrite the draft, then V runs again |
| Job **completed** | **Delete** the draft when the delivery exists and the user did not say `Keep draft after final` |

After a successful W, the checkpoint includes:

`Removed: technical_overview_draft.md (completed; regenerate on revise or stale).`

## Files that stay

- `job.yaml`
- `decisions.md`
- `review_report.md` — the last review
- `technical_overview.md` — after W

## Pass paths, not a styled copy

The host gives P, V, and W **paths**. Do not paste the CSS-styled `technical_overview.md` into the prompt.
