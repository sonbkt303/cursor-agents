# Business Discovery Pipeline — Role glossary (SSoT)

| Mnemonic | Display name | Agent file | Output artifact |
|----------|--------------|------------|-----------------|
| **O** | Orchestrator (in-skill) | `orchestrator` or skill runtime | `job.yaml`, `## BusinessDiscoveryJob`, Pipeline Status |
| **R** | Research | `domain-research-agent` | `domain_context.md` |
| **B** | Business Analyst | `ba-agent` | `business_overview_draft.md` |
| **V** | Verifier (Review) | `review-agent` | `review_report.md` + score |
| **W** | Writer | `writer-agent` | `business_overview.md` |

Order: `R → [user] → B → V → [user] → W` — see [`artifact-layout.md`](artifact-layout.md).

Rubric: [`rubric.md`](rubric.md).