# Task Breakdown Template

Self-contained style guide and skeleton for **task breakdown & estimate** documents. Independent from `document-style.md` — use this template only for sprint planning breakdowns.

**Golden reference:** `license_app/docs/architecture/meter-attributes-task-breakdown.md`

**Used by:** `writer-agent` when producing `{feature}-task-breakdown.md` from an approved implementation plan.

---

## 1. When to use

| Situation | Use this template |
|-----------|-------------------|
| Implementation plan / architecture decision is approved | Yes |
| Need subtasks with person-day estimates for sprint planning | Yes |
| Need Master Index + detail blocks for tracking | Yes |
| Architecture overview, ER diagrams, API spec | No — use `document-style.md` |

**Pairing rule:** Task breakdown doc links to the implementation plan; the plan links back to the breakdown. Plan = architecture, flows, risks; breakdown = tasks, estimates, subtask detail.

---

## 2. Embedded CSS (copy verbatim)

Paste this entire block at the top of every task breakdown output document inside `<style>` tags.

```css
/* ── Report layout ── */
.report-meta { color: #57606a; font-size: 0.95rem; line-height: 1.6; margin: 0 0 1.25rem; }
.report-meta strong { color: #24292f; }
.doc-subtitle { font-size: 1.05rem; color: #57606a; font-weight: 400; margin: -0.25rem 0 1.25rem; }

/* ── Callouts ── */
.callout { border-left: 4px solid #0969da; background: #f6f8fa; padding: 12px 16px; margin: 1rem 0; border-radius: 0 6px 6px 0; font-size: 0.97rem; line-height: 1.55; }
.callout-success { border-left-color: #1a7f37; background: #f0fff4; }
.callout-warning { border-left-color: #bf8700; background: #fffbeb; }
.callout-danger  { border-left-color: #cf222e; background: #fff5f5; }
.callout-title   { font-weight: 700; margin-bottom: 6px; color: #24292f; }

/* ── Overall conclusion panel ── */
.conclusion-panel {
  border: 1px solid #c6e6c6;
  border-radius: 8px;
  overflow: hidden;
  margin: 1.5rem 0 2rem;
  box-shadow: 0 2px 10px rgba(26, 127, 55, 0.08);
}
.conclusion-header {
  display: flex;
  align-items: center;
  gap: 10px;
  background: linear-gradient(180deg, #1a472a 0%, #216e3a 100%);
  color: #fff;
  padding: 12px 20px;
  font-weight: 700;
  font-size: 0.92rem;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.conclusion-header::before {
  content: "✓";
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  background: rgba(255, 255, 255, 0.18);
  border-radius: 50%;
  font-size: 0.78rem;
  flex-shrink: 0;
}
.conclusion-body {
  background: linear-gradient(180deg, #fafffe 0%, #f6fbf7 100%);
  padding: 18px 22px;
}
.conclusion-lead {
  font-size: 1.02rem;
  line-height: 1.55;
  color: #1f2328;
  margin: 0;
}

/* ── Stats tables ── */
.stats-wrap { display: flex; flex-wrap: wrap; gap: 1.5rem; margin: 1rem 0; }
.stats-table { width: auto; font-size: 0.95rem; border-collapse: collapse; }
.stats-table th { background: #f6f8fa; font-weight: 600; text-align: left; padding: 6px 14px; border: 1px solid #d0d7de; }
.stats-table td { padding: 6px 14px; border: 1px solid #d0d7de; }
.stats-table .col-estimate { text-align: right; font-weight: 700; color: #0969da; }

/* ── Global markdown tables ── */
table { border-collapse: collapse; width: 100%; font-size: 0.92rem; margin: 0.75rem 0; }
th { background: #f6f8fa; font-weight: 600; text-align: left; }
th, td { border: 1px solid #d0d7de; padding: 6px 10px; vertical-align: top; }
code { font-size: 0.88em; background: #eff1f3; padding: 1px 5px; border-radius: 4px; }

/* ── Task / index tables ── */
.task-table .col-id { text-align: center; font-weight: 600; color: #57606a; white-space: nowrap; width: 7%; }
.task-table .col-repo { text-align: center; white-space: nowrap; width: 6%; }
.task-table .col-estimate { text-align: right; white-space: nowrap; font-weight: 600; width: 10%; }
.task-table .col-summary { font-size: 0.88rem; color: #424a53; line-height: 1.45; }
.task-table .col-detail { text-align: center; white-space: nowrap; width: 5%; }
.task-table .subtotal-row td { background: #eef3f7; font-weight: 700; }
.task-table .subtotal-row .col-estimate { color: #0969da; }
.index-table { font-size: 0.88rem; }
.index-table .col-id { text-align: center; font-weight: 600; color: #57606a; width: 10%; }
.index-table .col-area { text-align: center; white-space: nowrap; width: 8%; }
.index-table .col-estimate { text-align: right; font-weight: 600; width: 12%; }
.index-table .col-summary { font-size: 0.86rem; color: #424a53; }
.index-table .grand-total td { background: #eef3f7; color: #24292f; font-weight: 700; border-top: 2px solid #0969da; }
.index-table .grand-total .col-id,
.index-table .grand-total .col-area,
.index-table .grand-total .col-summary,
.index-table .grand-total strong { color: #24292f; }
.index-table .grand-total .col-estimate { color: #0969da; }
.task-detail-block { border: 1px solid #d0d7de; border-radius: 6px; padding: 14px 18px; margin: 1rem 0 1.5rem; background: #fafbfc; }
.task-detail-block h4 { margin: 0 0 8px; font-size: 0.95rem; color: #57606a; text-transform: uppercase; letter-spacing: 0.03em; }
.task-prefix { display: inline-block; font-size: 0.78rem; font-weight: 700; padding: 1px 6px; border-radius: 4px; margin-right: 4px; letter-spacing: 0.02em; vertical-align: baseline; }
.task-prefix-be { background: #ddf4ff; color: #0550ae; border: 1px solid #54aeff; }
.task-prefix-fe { background: #fbefff; color: #6639ba; border: 1px solid #d8b9ff; }
.task-prefix-qa { background: #fff8c5; color: #7d4e00; border: 1px solid #d4a72c; }
.task-prefix-doc { background: #f6f8fa; color: #57606a; border: 1px solid #d0d7de; }
.task-prefix-spike { background: #fff0c5; color: #953800; border: 1px solid #bf8700; }
.task-prefix-ops { background: #ffebe9; color: #a40e26; border: 1px solid #ff8182; }

/* ── Badges ── */
.estimate-badge {
  display: inline-block;
  background: #ddf4ff;
  border: 1px solid #0969da;
  color: #0550ae;
  padding: 2px 10px;
  border-radius: 10px;
  font-size: 0.82rem;
  font-weight: 700;
  margin-left: 8px;
  vertical-align: middle;
  letter-spacing: 0.02em;
}

h2 { border-bottom: 1px solid #d0d7de; padding-bottom: 0.35em; margin-top: 2em; }
h3 { margin-top: 1.25em; color: #24292f; }
.section-desc { font-size: 0.95rem; color: #57606a; margin: 0 0 10px; line-height: 1.5; }
.change-box { background: #f6f8fa; border: 1px solid #d0d7de; border-radius: 6px; padding: 12px 16px; margin: 10px 0; font-size: 0.95rem; line-height: 1.55; }
.change-box h3 { margin: 0 0 8px; font-size: 1.02rem; }

.section-header { background: linear-gradient(135deg, #24292f 0%, #424a53 100%); color: #fff; padding: 12px 18px; border-radius: 6px; margin: 2.5rem 0 1.25rem; }
.section-header h2 { color: #fff; border: none; margin: 0; padding: 0; font-size: 1.12rem; letter-spacing: 0.01em; }
```

Do **not** use GitHub admonitions (`> [!IMPORTANT]`). Use `.callout`, `.change-box`, and `.conclusion-panel` instead.

---

## 3. Document skeleton

Output file naming: `docs/architecture/{feature}-task-breakdown.md` (or project convention).

Replace placeholders: `{{FEATURE_NAME}}`, `{{REPOS}}`, `{{PLAN_LINK}}`, `{{PLAN_FILENAME}}`, `{{VERSION}}`, `{{DATE}}`, phase/group/task content.

```markdown
# {{FEATURE_NAME}} — Task Breakdown & Estimates

<style>
/* Paste §2 CSS verbatim */
</style>

<p class="report-meta">
  <strong>Version:</strong> {{VERSION}} &nbsp;|&nbsp;
  <strong>Status:</strong> Draft — task breakdown &amp; estimates &nbsp;|&nbsp;
  <strong>Audience:</strong> Engineering leads, developers &nbsp;|&nbsp;
  <strong>Last updated:</strong> {{DATE}} &nbsp;|&nbsp;
  <strong>Repositories:</strong> {{REPOS}} &nbsp;|&nbsp;
  <strong>Full plan:</strong> <a href="./{{PLAN_FILENAME}}">{{PLAN_FILENAME}}</a>
</p>

## Table of Contents

- [Executive summary](#executive-summary)
- [Estimate at a Glance](#estimate-at-a-glance)
- [Phase 0 — Spike](#phase-0--spike)
- [Backend — {{BE_REPO}}](#backend--{{be_repo_anchor}})
  - [B1. …](#b1-…)
- [Frontend — {{FE_REPO}}](#frontend--{{fe_repo_anchor}})
  - [F1. …](#f1-…)
- [Integration & QA](#integration--qa)
- [Master Task Index](#master-task-index)
- [Task Details](#task-details)
- [Estimate Notes](#estimate-notes)

## Executive summary

<div class="stats-wrap">
<table class="stats-table">
<thead>
<tr><th>Metric</th><th class="col-estimate">Value</th></tr>
</thead>
<tbody>
<tr><td>Total estimate</td><td class="col-estimate">~Xd</td></tr>
<tr><td>Timeline</td><td class="col-estimate">~X calendar days</td></tr>
<tr><td>Backend tasks</td><td class="col-estimate">~Xd</td></tr>
<tr><td>Frontend tasks</td><td class="col-estimate">~Xd</td></tr>
<tr><td>Integration &amp; QA</td><td class="col-estimate">Xd</td></tr>
</tbody>
</table>
</div>

<div class="conclusion-panel">
<div class="conclusion-header">Estimate at a glance</div>
<div class="conclusion-body">
<p class="conclusion-lead">One-sentence business summary for <strong>{{FEATURE_NAME}}</strong>. Use this document for sprint planning; see the <a href="./{{PLAN_FILENAME}}">implementation plan</a> for architecture, flows, risks, and open questions.</p>
</div>
</div>

<div class="change-box">
<h3>How to read this document</h3>
<ol>
<li><strong><a href="#estimate-at-a-glance">Estimate at a Glance</a></strong> — phase-level rollup before detailed tasks.</li>
<li><strong><a href="#phase-0--spike">Phase 0</a> → Backend → Frontend → <a href="#integration--qa">Integration &amp; QA</a></strong> — task tables with ID, Summary, repo, estimate, and Detail link columns.</li>
<li><strong><a href="#master-task-index">Master Task Index</a></strong> — compact tracking table with parent-level summaries.</li>
</ol>
<p><strong>Component prefixes</strong> (prepended to every Summary):</p>
<table class="stats-table">
<thead><tr><th>Prefix</th><th>Component</th><th>Scope</th></tr></thead>
<tbody>
<tr><td><code>[BE]</code></td><td>Backend</td><td>API, service, cron, migration, unit tests</td></tr>
<tr><td><code>[FE]</code></td><td>Frontend</td><td>UI, state, validation</td></tr>
<tr><td><code>[QA]</code></td><td>Integration &amp; QA</td><td>E2E tests, UAT support</td></tr>
<tr><td><code>[DOC]</code></td><td>Documentation</td><td>API contract, runbook</td></tr>
<tr><td><code>[SPIKE]</code></td><td>Spike / POC</td><td>Phase 0 research, client confirmation</td></tr>
<tr><td><code>[OPS]</code></td><td>Operations</td><td>Staging dry-run, manual trigger</td></tr>
</tbody>
</table>
</div>

<div class="section-header"><h2>Estimate at a Glance</h2></div>

<table class="stats-table">
<thead>
<tr><th>Area</th><th>Tasks</th><th class="col-estimate">Estimate</th></tr>
</thead>
<tbody>
<tr><td>Phase 0 — Spike</td><td>0.1–0.n</td><td class="col-estimate">Xd</td></tr>
<tr><td>Backend</td><td>B1–Bn</td><td class="col-estimate">~Xd</td></tr>
<tr><td>Frontend</td><td>F1–Fn</td><td class="col-estimate">~Xd</td></tr>
<tr><td>Integration &amp; QA</td><td>I1–In</td><td class="col-estimate">Xd</td></tr>
<tr><td><strong>Total</strong></td><td></td><td class="col-estimate"><strong>~Xd</strong></td></tr>
</tbody>
</table>

<div class="section-header"><h2>Phase 0 — Spike</h2></div>

<p class="section-desc"><strong>Subtotal: Xd</strong></p>

<table class="task-table">
<thead>
<tr><th class="col-id">ID</th><th>Task</th><th class="col-summary">Summary</th><th class="col-repo">Repo</th><th class="col-estimate">Estimate</th><th class="col-detail">Detail</th></tr>
</thead>
<tbody>
<!-- rows -->
<tr class="subtotal-row"><td class="col-id"></td><td colspan="2"><strong>Subtotal Phase 0</strong></td><td class="col-repo"></td><td class="col-estimate"><strong>Xd</strong></td><td class="col-detail"></td></tr>
</tbody>
</table>

<div class="section-header"><h2>Backend — <code>{{BE_REPO}}</code></h2></div>

<p class="section-desc"><strong>Subtotal: ~Xd</strong></p>

### B1. Parent group title <span class="estimate-badge">Xd</span>

<table class="task-table">
<thead>
<tr><th class="col-id">ID</th><th>Task</th><th class="col-summary">Summary</th><th class="col-repo">Repo</th><th class="col-estimate">Estimate</th><th class="col-detail">Detail</th></tr>
</thead>
<tbody>
<!-- rows -->
<tr class="subtotal-row"><td class="col-id"></td><td colspan="2"><strong>Subtotal B1</strong></td><td class="col-repo"></td><td class="col-estimate"><strong>Xd</strong></td><td class="col-detail"></td></tr>
</tbody>
</table>

<!-- Repeat parent groups B2…Bn, then Frontend F1…Fn, then Integration & QA -->

<div class="section-header"><h2>Master Task Index</h2></div>

<table class="index-table">
<thead><tr><th class="col-id">ID</th><th>Task</th><th class="col-summary">Summary</th><th class="col-area">Area</th><th class="col-estimate">Estimate</th></tr></thead>
<tbody>
<!-- one row per parent group -->
<tr class="grand-total"><td class="col-id"></td><td colspan="2"><strong>Grand total</strong></td><td class="col-area"></td><td class="col-estimate"><strong>~Xd</strong></td></tr>
</tbody></table>

<div class="section-header"><h2>Task Details</h2></div>

<h3 id="phase-0-details">Phase 0 details</h3>
<!-- task-detail-block per subtask -->

<h3 id="backend-details">Backend details</h3>
<!-- task-detail-block per subtask -->

<h3 id="frontend-details">Frontend details</h3>
<!-- task-detail-block per subtask -->

<h3 id="integration--qa-details">Integration & QA details</h3>
<!-- task-detail-block per subtask -->

<div class="section-header"><h2>Estimate Notes</h2></div>

<div class="callout callout-success">
<div class="callout-title">Included in total</div>
<ul>
<li>…</li>
</ul>
</div>

<div class="callout callout-warning">
<div class="callout-title">Not included</div>
<ul>
<li>…</li>
</ul>
</div>

## Adversarial Self-Revision
<!-- Complete after adversarial-critic challenge. -->

| Question ID | Response type | Response | Doc change |
|-------------|---------------|----------|------------|
| | Revise / Answer / ACCEPTED_RISK | | |
```

---

## 4. Task table columns (hybrid format)

| Column | Content |
|--------|---------|
| **ID** | `0.x`, `Bx.y`, `Fx.y`, `Ix` |
| **Task** | Technical hint — file, endpoint, function name |
| **Summary** | Business-facing; prefix `[BE]`/`[FE]`/`[QA]`/`[DOC]`/`[SPIKE]`/`[OPS]`; **bold** key business rules |
| **Repo** | `BE` / `FE` / `BE+FE` |
| **Estimate** | person-days; `incl.` when counted in another task |
| **Detail** | Link `#task-xx` → detail block |

**Summary vs Task:** Summary = what the business gets; Task = how engineering implements it. Never duplicate the same wording in both columns.

---

## 5. Component prefix conventions

| Prefix | Component | Typical scope |
|--------|-----------|---------------|
| `[BE]` | Backend | API, service, cron, migration |
| `[FE]` | Frontend | UI, state, validation |
| `[QA]` | Integration & QA | E2E, UAT |
| `[DOC]` | Documentation | API contract, runbook |
| `[SPIKE]` | Spike / POC | Research, client confirmation |
| `[OPS]` | Operations | Staging dry-run, manual trigger |

Every Summary cell must start with a prefix. Adapt the prefix table in "How to read" to list actual repo names for the project.

---

## 6. HTML patterns

### Task table row

```html
<tr>
  <td class="col-id">B1.1</td>
  <td>Extend <code>updateLicense</code> PATCH — support <code>meterAttributes</code></td>
  <td class="col-summary">[BE] Enable saving <strong>Maximum Uses</strong> changes for meter attributes.</td>
  <td class="col-repo">BE</td>
  <td class="col-estimate">0.25d</td>
  <td class="col-detail"><a href="#task-b11">View</a></td>
</tr>
```

### Subtotal row

```html
<tr class="subtotal-row">
  <td class="col-id"></td>
  <td colspan="2"><strong>Subtotal B1</strong></td>
  <td class="col-repo"></td>
  <td class="col-estimate"><strong>1.25d</strong></td>
  <td class="col-detail"></td>
</tr>
```

### Master index row + grand total

```html
<tr>
  <td class="col-id">B1</td>
  <td>Cryptlex service layer</td>
  <td class="col-summary">[BE] Foundation layer for meter attribute create, update, delete, reset.</td>
  <td class="col-area">BE</td>
  <td class="col-estimate">1.25d</td>
</tr>
<tr class="grand-total">
  <td class="col-id"></td>
  <td colspan="2"><strong>Grand total</strong></td>
  <td class="col-area"></td>
  <td class="col-estimate"><strong>~14–15d</strong></td>
</tr>
```

### Task detail block — implementation (BE/FE)

```html
<div class="task-detail-block" id="task-b11">

### [BE] B1.1 — Extend updateLicense PATCH — support meterAttributes

**Goal:** Enable LMP to update <strong>Maximum Uses</strong> on existing licenses.

**Business context:**
- Cryptlex is source of truth — no local DB storage
- Applies to eligible product licenses only

**Acceptance criteria:**
- [ ] <strong>Maximum Uses</strong> changes saved successfully
- [ ] Errors returned clearly to caller
- [ ] Only eligible licenses affected

**Dependencies:** Phase 0

**Reference:** [Implementation plan §B1](./{{PLAN_FILENAME}}#b1-…)

</div>
```

### Task detail block — spike / DOC

Use **Exit criteria** instead of Acceptance criteria:

```html
**Exit criteria:**
- [ ] Open question resolved and documented
- [ ] Approach confirmed with client or tech lead
```

### Task detail block — QA / OPS

```html
**Goal:** Verify end-to-end flow for …

**Test scenario:**
- Steps to reproduce on staging

**Expected result:**
- [ ] Scenario passes
- [ ] No regression in related flows

**Dependencies:** B3, F1

**Reference:** [Implementation plan §Integration & QA](./{{PLAN_FILENAME}}#…)
```

---

## 7. ID and grouping rules

| Level | Pattern | Example |
|-------|---------|---------|
| Phase 0 subtasks | `0.1`, `0.2`, … | `0.1` POC API |
| Backend parent | `B1`–`Bn` | `B1` Cryptlex service layer |
| Backend subtask | `B1.1`, `B1.2`, … | `B1.1` PATCH meterAttributes |
| Frontend parent | `F1`–`Fn` | `F1` UI section |
| Frontend subtask | `F1.1`, … | `F1.1` Add section |
| Integration | `I1`–`In` (flat) | `I1` E2E view/edit |
| Detail anchor | `task-` + lowercase id | `task-b11`, `task-01`, `task-i1` |

**Master Index:** one row per parent group (not every subtask) + `grand-total` row.

**Subtotal row:** `colspan="2"` spans Task + Summary columns; leave ID and Detail cells empty.

**Estimate rollup:** subtask estimates in a parent group must sum to the parent subtotal; phase subtotals must sum to grand total (allow `~` range when uncertain).

---

## 8. Writer workflow

1. Read approved implementation plan or architecture decision — do not invent scope
2. Identify phases: Phase 0 (spike), Backend, Frontend, Integration & QA (adapt if single-repo or no FE)
3. Group work into parent tasks (B1, F1, …) with subtasks
4. Assign person-day estimates per subtask
5. Write **Task** (technical) and **Summary** (business + prefix) for each row
6. Build Master Index from parent groups only
7. Write one `task-detail-block` per subtask; anchor IDs must match Detail links
8. Add Estimate Notes: what is included vs excluded from the total
9. Cross-link to implementation plan in `report-meta`, conclusion panel, and Reference fields

---

## 9. Checklist

Before finalizing a task breakdown document:

- [ ] `<style>` block from §2 pasted verbatim at top of output
- [ ] `report-meta` with Version, Status, Audience, Last updated, Repositories, Full plan link
- [ ] TOC with anchors for all phases, Master Index, Task Details, Estimate Notes
- [ ] Executive summary: `stats-wrap` + `conclusion-panel`
- [ ] "How to read" `change-box` with component prefix table
- [ ] Estimate at a Glance rollup table
- [ ] Each phase has `section-header`, `section-desc` subtotal, parent groups with `estimate-badge`
- [ ] Task tables: ID, Task, Summary, Repo, Estimate, Detail columns + subtotal rows
- [ ] Every Summary starts with `[BE]`/`[FE]`/`[QA]`/`[DOC]`/`[SPIKE]`/`[OPS]` and bolds key business terms
- [ ] Master Index with parent-level rows + `grand-total` (light background, dark text)
- [ ] Task Details: one `task-detail-block` per subtask; anchors match Detail links
- [ ] Estimate Notes: included / not included callouts
- [ ] `## Adversarial Self-Revision` placeholder table at end
- [ ] No scope invented beyond the approved plan
- [ ] Does **not** use `document-style.md` or `report-item` cards for subtasks
