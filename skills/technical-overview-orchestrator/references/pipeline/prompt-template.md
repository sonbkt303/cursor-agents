# Prompt templates

## Start

```text
Use technical-overview-orchestrator.
Execution mode: interactive
Source: artifacts/business-discovery/business_overview.md
Output dir: artifacts/technical-overview
```

## Start with a repository (section 6)

```text
Use technical-overview-orchestrator.
Execution mode: interactive
Source: artifacts/business-discovery/business_overview.md
Output dir: artifacts/technical-overview
Repo: <absolute path to the product repo>
```

## Resume

```text
Use technical-overview-orchestrator.
Output dir: artifacts/technical-overview
Resume from job.yaml.
```

## Via orchestrator

```text
Use orchestrator.
Pipeline: TechnicalOverview
Source: artifacts/business-discovery/business_overview.md
Output dir: artifacts/technical-overview
Emit Pipeline Status after each step.
```
