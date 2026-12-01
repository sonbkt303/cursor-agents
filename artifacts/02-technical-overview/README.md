# artifacts/02-technical-overview

Step 2 of 3. Requires a completed job in `artifacts/01-business-discovery/`. The next folder is `artifacts/03-modules/`, and only after this job is `completed`.

One job = **fixed files** directly in this folder (no subfolder per `job_id` or project name).

Schema and file lifecycle: [`skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md`](../../skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md).

Manifest: **`job.yaml`**, synced after every checkpoint (see [`job-schema.md`](../../skills/technical-overview-orchestrator/references/pipeline/job-schema.md)).

Schema sample: [`_example/job.yaml`](./_example/job.yaml). Do not run the pipeline against `_example`.

Business source: `artifacts/01-business-discovery/business_overview.md` (discovery job `completed`).
