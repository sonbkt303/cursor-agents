# Technical Overview Pipeline — Role glossary (SSoT)

| Mnemonic | Display name | Agent file | Output artifact |
|----------|--------------|------------|-----------------|
| **O** | Orchestrator (in-skill) | `orchestrator` or skill runtime | `job.yaml`, `## TechnicalOverviewJob`, Pipeline Status |
| **P** | Solution decomposition | `solution-decomposition-agent` | `technical_overview_draft.md` |
| **V** | Verifier (Review) | `review-agent` | `review_report.md` + score |
| **W** | Writer | `writer-agent` | `technical_overview.md` |

Order: `[user] → P → V → [user] → W` — see [`artifact-layout.md`](artifact-layout.md).

Rubric: [`rubric.md`](rubric.md).

`architecture-agent` and `adversarial-critic` are not roles in this pipeline.
