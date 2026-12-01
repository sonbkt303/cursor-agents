# Prompt templates

## Start

```text
Use module-design-orchestrator.
Execution mode: interactive
Technical overview: artifacts/02-technical-overview/technical_overview.md
Output dir: artifacts/03-modules
```

## Resume one module

```text
Use module-design-orchestrator.
Output dir: artifacts/03-modules/M01-auth-rbac
Resume from job.yaml.
```

## Add features to a module that already has finals

```text
Use module-design-orchestrator.
Output dir: artifacts/03-modules/M01-auth-rbac
Resume from job.yaml.
Add features: <4.1 group names>
```

Keep `features/<id>/feature.md` files the user did not put back in scope. Refresh the module ER index.

## Via orchestrator

```text
Use orchestrator.
Pipeline: ModuleDesign
Technical overview: artifacts/02-technical-overview/technical_overview.md
Output dir: artifacts/03-modules
Emit Pipeline Status after each step.
```
