# Guide: business-discovery-orchestrator

## When to use it

A vague software brief → business analysis → review → a **business overview** for the customer.

## Template and artifacts

- Brief and style: [`templates/brd-template.md`](../../../../templates/brd-template.md) (§A, **§B.1**, §B.2 language, §B.3 forbidden sections, §D)
- Delivery structure: [`BRD_Template_PhanTichNghiepVu.md`](../../../../BRD_Template_PhanTichNghiepVu.md)
- Default language is **Vietnamese** (`locale: vi`). English copy: `Locale: en`. Vietnamese is business-document prose, with no mixed English–Vietnamese sentences. Specialized terms stay in the original language and are defined in the glossary.
- No sections **Out of scope**, **Future phases**, or **Business rules**. When `locale` is `vi` those forbidden headings are Ngoài phạm vi, Giai đoạn sau, and Quy tắc nghiệp vụ.
- Fixed file names: [`artifact-layout.md`](artifact-layout.md)

## How to invoke

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.
```

Copy **§A** from `templates/brd-template.md`. Or `@orchestrator` + `Pipeline: BusinessDiscovery`.

## Draft vs final

- **`business_overview_draft.md`**: only while analysis, review, or the final write is in progress. The rubric and Writer use it. Do not send it to the customer.
- **`business_overview.md` (customer copy)**: a mind map of the work areas, a table of who does the work today, a table of one job from start to report, and for each area a Today / With the system table. Business language only — see template **§B.1**. When `locale` is `vi` those tables are Hôm nay / Khi có hệ thống.
- After **`business_overview.md`** exists, the skill **deletes the draft** by default. To keep it, say `Keep draft after final`.
- Another review cycle: `Revise BA` → recreate the draft → V → W.

Detail: [`artifact-layout.md`](artifact-layout.md).

## Output (one job)

Repo layout: [`artifacts/README.md`](../../../../artifacts/README.md).

```
artifacts/01-business-discovery/
  job.yaml
  domain_context.md
  business_overview_draft.md
  review_report.md
  business_overview.md
```

**`job.yaml`** is the manifest (`BusinessDiscoveryJob`). It is updated after every checkpoint and is how you **resume** (`Output dir: artifacts/01-business-discovery`).

## Resume a job

```text
@business-discovery-orchestrator
Use business-discovery-orchestrator.
Output dir: artifacts/01-business-discovery
Resume from job.yaml.
```

## Flow and forms

AskQuestion — [`user-question-pack.md`](user-question-pack.md).

## Roles

| Role | Output |
|------|--------|
| R | `domain_context.md` |
| B | `business_overview_draft.md` |
| V | `review_report.md` |
| W | `business_overview.md` |

## Setup

`scripts/setup.ps1` or `setup.sh`.

## Next step

This skill is step 1 of 3: business discovery, then technical overview, then module design. When `business_overview.md` is `completed`, the next step is `@technical-overview-orchestrator` (module codes, dependencies, capability diagrams). The skill names that step and stops. It does not start it.

Guide: [`skills/technical-overview-orchestrator/references/pipeline/USER-GUIDE.md`](../../../technical-overview-orchestrator/references/pipeline/USER-GUIDE.md).
