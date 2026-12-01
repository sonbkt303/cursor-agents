# artifacts/technical-overview

One job = **fixed files** directly in this folder (no subfolder per `job_id` or project name).

Schema and file lifecycle: [`skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md`](../../skills/technical-overview-orchestrator/references/pipeline/artifact-layout.md).

Manifest: **`job.yaml`**, synced after every checkpoint (see [`job-schema.md`](../../skills/technical-overview-orchestrator/references/pipeline/job-schema.md)).

Schema sample: [`_example/job.yaml`](./_example/job.yaml). Do not run the pipeline against `_example`.

Business source: `artifacts/business-discovery/business_overview.md` (discovery job `completed`).
