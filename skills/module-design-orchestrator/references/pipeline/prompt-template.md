# Prompt templates

## Start

```text
Use module-design-orchestrator.
Execution mode: interactive
Technical overview: artifacts/technical-overview/technical_overview.md
Output dir: artifacts/modules
```

## Resume one module

```text
Use module-design-orchestrator.
Output dir: artifacts/modules/M01-auth-rbac
Resume from job.yaml.
```

## Add features to a module that already has finals

```text
Use module-design-orchestrator.
Output dir: artifacts/modules/M01-auth-rbac
Resume from job.yaml.
Add features: <4.1 group names>
```

Keep `features/<id>/feature.md` files the user did not put back in scope. Refresh the module ER index.

## Via orchestrator

```text
Use orchestrator.
Pipeline: ModuleDesign
Technical overview: artifacts/technical-overview/technical_overview.md
Output dir: artifacts/modules
Emit Pipeline Status after each step.
```
