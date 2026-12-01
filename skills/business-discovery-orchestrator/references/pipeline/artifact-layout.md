# Artifact layout (SSoT) — Business discovery phase

Repo root layout: [`artifacts/README.md`](../../../../artifacts/README.md).

The pipeline folder is **`01-business-discovery`** (step 1 of 3) and the **file names are fixed**. Do not add a subfolder per project or `job_id`.

Project identity (`project_name`, `customer_name`, `job_id`) lives **only** in `job.yaml` (the manifest).

## Canonical tree

```text
artifacts/01-business-discovery/
  job.yaml                    # manifest — BusinessDiscoveryJob (SSoT on disk)
  domain_context.md           # R — research (kept)
  business_overview_draft.md  # B — only while drafting or revising
  review_report.md            # V — kept (score history)
  business_overview.md        # W — customer delivery (styled)
```

`domain_context.md`, `business_overview_draft.md`, and `business_overview.md` are written in `job.locale` (default `vi`). The draft and the customer copy follow `BRD_Template_PhanTichNghiepVu.md`. They do not contain Out of scope, Future phases, or Business rules.

## Manifest `job.yaml`

| | |
|---|---|
| **Contents** | Same schema as the chat block `## BusinessDiscoveryJob` ([`job-schema.md`](job-schema.md)) |
| **Created** | Right after intake — `output_dir` = `artifacts/01-business-discovery`, write `job.yaml` **before** role R |
| **Updated** | After **every** checkpoint: `status`, `blocking_questions`, `review`, `user_gate`, `retry`, `interactive` |
| **Resume** | Read `artifacts/01-business-discovery/job.yaml` plus the artifacts already on disk; emit a short checkpoint. Do not guess state from an old chat |
| **Chat vs disk** | The transcript is a log. **`job.yaml` and artifact paths are the source of truth** when a session continues |
| **New job** | A different `project_name` or a new brief — confirm with the user (archive or overwrite artifacts in the same folder) |

The checkpoint **must** include this line after the disk sync:

`Updated: artifacts/01-business-discovery/job.yaml`

## Paths in the job

Inside `artifacts:` of the job (and of `job.yaml`):

```yaml
artifacts:
  job: "artifacts/01-business-discovery/job.yaml"
  domain_context: "artifacts/01-business-discovery/domain_context.md"
  business_overview_draft: "artifacts/01-business-discovery/business_overview_draft.md"
  review_report: "artifacts/01-business-discovery/review_report.md"
  business_overview: "artifacts/01-business-discovery/business_overview.md"
```

`output_dir` is always `artifacts/01-business-discovery`.

## Why a draft exists

| Stage | Why the draft is needed |
|-------|-------------------------|
| **B → V** | `review-agent` scores **domain_context + draft** (rubric), not a heavy HTML/CSS file |
| **V → W** | Writer copies the draft and adds style. The draft is easy to diff and has no markup mixed in |
| **Revise BA** | Edit the draft and run V again. An old final can be out of date |

**Final** (`business_overview.md`) is the customer deliverable. **Draft** is the internal working copy.

The draft does **not** replace `domain_context` (research) or `review_report` (score and feedback).

## Draft lifecycle (default)

```text
[No draft] → B writes business_overview_draft.md
  → V, W
  → status: completed + business_overview.md delivered
  → DELETE business_overview_draft.md (recommended) unless the user keeps it for comparison
```

| Event | Draft |
|-------|--------|
| User **Revise research** | Keep or delete the draft (it is invalid). B recreates it after R |
| User **Revise BA** | Overwrite or recreate `business_overview_draft.md` |
| Job **completed** | **Delete** `business_overview_draft.md` when `business_overview.md` exists and the user did not ask to keep it |
| User wants **another review** (V) | B (or the skill) **recreates** the draft from `domain_context` and the brief |

After a successful W, the orchestrator or skill writes in the checkpoint:

`Removed: business_overview_draft.md (completed; regenerate on Revise BA).`

Keep the draft only when the user says `Keep draft after final`, or while job `status` is not `completed`.

## Files that stay in the job folder (once created)

- `job.yaml` — manifest (always kept, including `completed` and `aborted`)
- `domain_context.md` — research source, retry R
- `review_report.md` — last review trace
- `business_overview.md` — official copy (after W)

## Legacy

`artifacts/brd/`, `brd_draft.md`, `BRD_*.md`, and a subfolder `artifacts/01-business-discovery/<job_id>/` are not used for a new job.
