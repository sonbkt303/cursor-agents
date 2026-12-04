# Module Design Pipeline — Role glossary (SSoT)

| Mnemonic | Display name | Agent file | Output artifact |
|----------|--------------|------------|-----------------|
| **O** | Orchestrator (in-skill) | `orchestrator` or skill runtime | `job.yaml`, `index.yaml`, `## ModuleDesignJob`, Pipeline Status |
| **A** | Architecture | `architecture-agent` | `platform_proposal.md` when platform is open; `api_contract_proposal.md` when the contract is open; `coding_convention_proposal.md` when conventions are open; `design_system_proposal.md` when the design system is open; `main_layout_proposal.md` when the main layout is open; `choice_proposal.md` when choices are open; otherwise `module_overview_draft.md` and in-scope `features/<id>/feature_draft.md` files |
| **V** | Verifier (Review) | `review-agent` | `review_report.md` + per-file scores + module gate |
| **S** | Security | `security-agent` | `security.verdict` on `job.yaml` when any in-scope feature is `security_sensitive`. No file |
| **W** | Writer | `writer-agent` | `module_overview.md` and in-scope `features/<id>/feature.md` files. After the user accepts the flow-preview question: `ui-preview/<id>/`. After the user accepts the test question: `test_scenarios_draft.md`, then `test_scenarios.md` |

Order: `[platform] → [confirm platform file] → [API contract?] → [contract] → [confirm api_contract] → [coding convention?] → [conventions] → [confirm convention file] → [design system?] → [design system] → [confirm design system] → [main layout?, only when the design system is accepted] → [main layout] → [confirm main layout] → [user: module] → [user: features] → [choices] → A → V → [S] → [summary + user] → W → [add module to the menu?, when the main layout is accepted] → [user: flow preview, when the design system is accepted] → [W ui-preview] → [user] → [user: test scenarios, only after that feature's preview is settled] → [W test draft] → [user] → [W test file] → [consistency, when a locked ID disagrees]` — see [`artifact-layout.md`](artifact-layout.md) and [`consistency.md`](consistency.md).

Rubric: [`rubric.md`](rubric.md).

`solution-decomposition-agent` and `adversarial-critic` are not roles in this pipeline.
