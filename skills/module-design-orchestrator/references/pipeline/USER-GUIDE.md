# Guide: module-design-orchestrator

## When to use it

`technical_overview.md` exists (technical overview job `completed`) and you need the design of **one module**: the module overview, plus a detail file for each capability group you choose.

If the technical overview does not exist yet, run `@technical-overview-orchestrator` first.

A **feature** is one group in that module's mục 4.1. A node inside the group (for example login inside authentication) stays in that feature file. It is not its own file.

## Templates and artifacts

- Overview: [`templates/module-overview-template.md`](../../../../templates/module-overview-template.md)
- Feature: [`templates/feature-design-template.md`](../../../../templates/feature-design-template.md)
- Test scenarios: [`templates/test-scenarios-template.md`](../../../../templates/test-scenarios-template.md). Written only after you accept the question that follows a locked feature
- Base CSS: [`templates/document-style.md`](../../../../templates/document-style.md) §3. The overview also uses §C of the module template
- Language of module and feature drafts comes from the technical overview job (`locale`, default Vietnamese). `platform_decisions.md` and `coding_conventions.md` are always English
- Folder tree: [`artifact-layout.md`](artifact-layout.md)

## How to invoke

```text
@module-design-orchestrator
Use module-design-orchestrator.
Execution mode: interactive
Technical overview: artifacts/02-technical-overview/technical_overview.md
Output dir: artifacts/03-modules
```

Or `@orchestrator` + `Pipeline: ModuleDesign`.

## Draft and delivery

- **Draft**: markdown and mermaid for review. Do not send it out.
- **Delivery**: `module_overview.md` and `features/<id>/feature.md`, after the module gate passes and you approve. `<id>` is an English folder (`features/auth/`), not the mục 4.1 label.
- **Test scenarios**: `features/<id>/test_scenarios.md`, after you accept the question on a locked feature. The draft is `test_scenarios_draft.md` and has no CSS. Main flow, minor flow, and edge case come from that `feature.md`.
- After the delivery is written, the skill **deletes drafts** unless you say `Keep draft after final`.
- **`platform_decisions.md`**: four bullets — runtime, database, API style, and auth mechanism. You confirm the file before it is locked. Shared integration bullets (id type, time, error envelope, pagination) can be added one at a time after you accept that bullet. Locked once, reused by every module.
- **`coding_conventions.md`**: project-wide code style. You confirm the file, or defer it and still design modules. Review does not score it.
- A feature you do not select has no folder. The overview still names that feature's entities, with no columns and no technology decision.

## Output

```text
artifacts/03-modules/
  index.yaml
  platform_decisions.md
  platform_proposal.md            # only while the four bullets are still being chosen
  coding_conventions.md
  coding_convention_proposal.md   # only while convention sections are still being chosen
  M01-auth-rbac/
    job.yaml
    module_overview.md
    features/
      auth/
        feature.md
        test_scenarios.md          # after you accept the test question
      permission/
        feature.md
```

`module_overview.md` records how this module applies the platform, and choices shared by two or more features in the module. `features/auth/feature.md` records the flow, contract, and schema of that group only. Naming rules: [`job-schema.md`](job-schema.md) section Feature id. Authentication → `auth`, permissions → `permission`.

## Resume

```text
@module-design-orchestrator
Use module-design-orchestrator.
Output dir: artifacts/03-modules/M01-auth-rbac
Resume from job.yaml.
```

To continue a project gate before any module is chosen, use `Output dir: artifacts/03-modules` and `Resume from index.yaml.`

The skill recomputes the SHA-256 of the business overview and the technical overview. If a hash changed, it rewrites only the changed features, then scores again.

To add a feature to a module that already has a delivery: `Add features: <mục 4.1 group name>`. Existing feature files stay.

## Flow

AskQuestion — [`user-question-pack.md`](user-question-pack.md). The form is Vietnamese. Technical terms (module, feature, runtime, API, auth, ER, gate) stay in English.

1. If the platform is not locked: agent A proposes runtime, database, API style, and the auth mechanism. Each row offers the recommendation, the other option, or Other with one value you type. Other rewrites that row only, at most 3 times. When all four rows have a value, the host writes `platform_decisions.md` as four bullets and asks if you are satisfied. Other on that question edits one bullet, at most 3 times. Yes locks the file. Those four are not asked again inside a feature.
2. The next question asks whether to define coding conventions. If you say yes, agent A proposes naming, source tree, and errors, logs, tests. When every section has a value, the host writes `coding_conventions.md` and asks if you are satisfied. You confirm, edit one section, defer, or stop. Để sau does not block design. Review does not score this file.
3. The agent recommends one module whose dependencies are already done, then you pick the module on the form. You can pick a different row.
4. The agent shows how that module's mục 4.1 groups break into features (name, English id, nodes inside each group). You choose which features to design now. A feature you do not select is deferred. The note question is emphasis for this run. A note that merges, splits, or renames a group stops the job so the technical overview can change.
5. Agent A lists parameters those rows left open (for example access lifetime, or how many failed logins lock the account). You pick the recommendation, the other option, or leave it undecided. A value shared by two features is stored once on the module overview. A value only one feature uses is stored in that feature. Drafts cite the ID and do not copy the value. If nothing is open, this step is skipped.
6. Agent A writes the overview draft and a draft for each selected feature.
7. Agent V scores each file. Below 75, any dimension below 60, or a Critical: A revises, at most 2 consecutive FAILs.
8. Identity and access features (authentication, login, session, password, permissions): agent S reviews before you see the draft.
9. You read a short summary (scores, findings, decisions already stored), then approve, send design feedback, or ask for a source change.
10. Design feedback sends A back to revise the row that owns the decision, then V scores again. It does not copy that value into a second file.
11. A wrong capability group stops the job. Update the technical overview, then resume. A wrong module or a wrong business fact updates the business overview first. A different runtime, database, API style, or auth mechanism is `Adjust platform`, which asks the platform again, clears the parameter choices that hung off it, and proposes coding conventions again when those were already accepted.
12. When you approve, Writer writes the design files. If a selected feature has no `test_scenarios.md`, the same reply asks whether to write test cases. Skip records those features and does not ask them again.
13. Yes writes `test_scenarios_draft.md` with no CSS: main flow, minor flow, and edge case, taken from the locked `feature.md`. You accept the draft, or send one revision that names the feature id.
14. Writer then writes `test_scenarios.md`. When nothing is left to ask, the reply names one module that is still not done. That module is a new job.

## Roles

| Role | Output |
|------|--------|
| A | `platform_proposal.md`, `coding_convention_proposal.md`, `choice_proposal.md`, or the drafts |
| V | `review_report.md` |
| S | `security_report.md` when a feature touches identity or access |
| W | `module_overview.md`, `features/<id>/feature.md`. After you accept the test question: `test_scenarios_draft.md`, then `test_scenarios.md` |

## After each step

Every reply ends with **Bước tiếp theo**. It names the next step and either points at the form or gives the exact message to send. A step that needs no choice still waits for that message, because this skill does not continue on its own.

```text
@module-design-orchestrator
Use module-design-orchestrator.
Output dir: artifacts/03-modules/M01-auth-rbac
Resume from job.yaml.
```

Replace the output dir with the module folder named in the checkpoint.

## Next step

This skill is step 3 of 3. It runs only after business discovery and the technical overview are both `completed`. When the module delivery is `completed`, the skill stops. A locked feature that still has no `test_scenarios.md`, and was not skipped, is asked before that stop. The next module is a new job of this same skill. An earlier stage reopens only when you ask to change that source.

## Setup

`scripts/setup.ps1` or `setup.sh` (run once more so the new skill is symlinked).
