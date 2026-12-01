# cursor-agents

Personal Cursor **subagents** and **skills** synced across machines and projects via `~/.cursor/agents` and `~/.cursor/skills`.

**Usage guide:** [USAGE.md](./USAGE.md) — Quick path cho task hàng ngày, pipeline, prompt mẫu, cheat sheet.

## Agents

| Agent | Role |
|-------|------|
| `orchestrator` | Multi-agent pipeline coordinator (entry point) |
| `domain-research-agent` | Domain research, glossary, clarifying questions → `domain_context.md` |
| `ba-agent` | Business analysis draft → `business_overview_draft.md` |
| `solution-decomposition-agent` | Technical overview draft from an approved business overview → `technical_overview_draft.md` |
| `requirement-analyzer` | Requirements specs with acceptance criteria |
| `architecture-agent` | Technical design and trade-offs |
| `adversarial-critic` | Devil's advocate / Socratic challenger |
| `review-agent` | Formal PASS / FAIL review |
| `writer-agent` | Module overviews, specs, ADRs, guides, runbooks, PR summaries |
| `security-agent` | AppSec for Node.js, infra (Docker/K8s/cloud/CI), and AI (LLM/RAG/MCP/agents) |

Each agent keeps its specialty. The pipeline chooses the document shape (`Template:` or `Output contract:`). Rule: [`docs/agent-role-boundary.md`](./docs/agent-role-boundary.md).

## Skills

| Skill | Role |
|-------|------|
| `appsec-research-orchestrator` | AppSec KB research pipeline (Mr P — Professional); batch, interactive, qa-only, single-role |
| `business-discovery-orchestrator` | Business discovery: research → BA → rubric → `business_overview.md`; default interactive |
| `technical-overview-orchestrator` | Technical overview: decomposition → rubric → `technical_overview.md`; needs a completed business overview |
| `module-design-orchestrator` | One module: chosen 4.1 features → rubric → `module_overview.md` and feature designs; needs a completed technical overview |
| `kb-write-topic` | Write one Knowledge Base topic quickly without multi-role pipeline |

Design order: business discovery, then technical overview, then module design. Each skill is one job. Finishing one does not start the next.

User guide (Vietnamese): [`skills/appsec-research-orchestrator/references/pipeline/USER-GUIDE.md`](./skills/appsec-research-orchestrator/references/pipeline/USER-GUIDE.md)

Invoke: `@appsec-research-orchestrator` or first line `Use appsec-research-orchestrator (Mr P — Professional).`

Business discovery guide: [`skills/business-discovery-orchestrator/references/pipeline/USER-GUIDE.md`](./skills/business-discovery-orchestrator/references/pipeline/USER-GUIDE.md) · artifacts: [`artifacts/README.md`](./artifacts/README.md)

Technical overview guide: [`skills/technical-overview-orchestrator/references/pipeline/USER-GUIDE.md`](./skills/technical-overview-orchestrator/references/pipeline/USER-GUIDE.md)

Module design guide: [`skills/module-design-orchestrator/references/pipeline/USER-GUIDE.md`](./skills/module-design-orchestrator/references/pipeline/USER-GUIDE.md)

Template: [`templates/brd-template.md`](./templates/brd-template.md) (alias: [`BRD_Template_PhanTichNghiepVu.md`](./BRD_Template_PhanTichNghiepVu.md))

## Documentation style

`writer-agent` uses the document templates below depending on deliverable type:

| Template | Use for |
|----------|---------|
| [`templates/document-style.md`](./templates/document-style.md) | Architecture, overviews, specs, ADRs, test/impact reports, guides, runbooks |
| [`templates/task-breakdown-template.md`](./templates/task-breakdown-template.md) | Task breakdown & estimates — self-contained CSS, task tables, Master Index, detail blocks (independent from document-style) |
| [`templates/brd-template.md`](./templates/brd-template.md) | Business overview — brief, CSS, skeleton (`business-discovery-orchestrator`) |
| [`templates/technical-overview-template.md`](./templates/technical-overview-template.md) | Technical overview — rules, extra CSS, skeleton (`technical-overview-orchestrator`) |
| [`templates/module-overview-template.md`](./templates/module-overview-template.md) | One module — catalog, boundary, logical ER (`module-design-orchestrator`) |
| [`templates/feature-design-template.md`](./templates/feature-design-template.md) | One 4.1 feature — flow, contracts, physical schema |

Golden reference for task breakdown: `license_app/docs/architecture/meter-attributes-task-breakdown.md`

- Applies across **all projects** on a machine after setup (user-level agents).
- If a target repo has stronger local conventions (`docs/DOCUMENT-STYLE.md`, `docs/REPORT-STYLE.md`, or existing styled report), those win.
- Update style → edit the relevant template (`templates/document-style.md` or `templates/task-breakdown-template.md`) + `agents/writer-agent.md` → commit/push → `git pull` on other machines.

## Quick setup

### This machine (first time)

**Git Bash / macOS / Linux:**

```bash
git clone <your-repo-url> cursor-agents
cd cursor-agents
./scripts/setup.sh
```

**PowerShell (Windows):**

```powershell
git clone <your-repo-url> cursor-agents
cd cursor-agents
.\scripts\setup.ps1
```

The script links `~/.cursor/agents` → `agents/` and each skill in `skills/` → `~/.cursor/skills/<skill-name>`. Existing paths are backed up automatically.

### Another machine

```bash
git clone <your-repo-url> cursor-agents
cd cursor-agents
./scripts/setup.sh   # or .\scripts\setup.ps1 on Windows
```

After pulling updates:

```bash
git pull
# No re-run needed — symlink already points to repo
```

Restart Cursor if new agents or skills do not appear immediately.

## How it works

```
~/.cursor/agents              ──symlink──>  cursor-agents/agents/*.md
~/.cursor/skills/<skill-name> ──symlink──>  cursor-agents/skills/<skill-name>/
                                                    │
                                                    └── git push/pull syncs across machines
```

User-level agents and skills apply to **all projects** on that machine. Project-level copies in `.cursor/agents/` or `.cursor/skills/` inside a repo take priority over user-level.

## Updating agents and skills

1. Edit files in `agents/` or `skills/`
2. Commit and push
3. `git pull` on other machines

## Optional: per-project agents

To share agents with a team inside one repo, copy files to that repo's `.cursor/agents/` (higher priority than user-level).

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Symlink fails on Windows | Run PowerShell as Administrator, or enable **Developer Mode** (Settings → System → For developers) |
| Agents not visible | Restart Cursor / Reload Window |
| Skills not visible | Restart Cursor / Reload Window; check `ls -la ~/.cursor/skills/appsec-research-orchestrator` |
| Wrong agents loaded | Check `ls -la ~/.cursor/agents` points to this repo |
| Wrong skills loaded | Check each skill symlink under `~/.cursor/skills/` points to this repo |

Custom target paths:

```bash
CURSOR_AGENTS_DIR=/path/to/.cursor/agents CURSOR_SKILLS_DIR=/path/to/.cursor/skills ./scripts/setup.sh
```
