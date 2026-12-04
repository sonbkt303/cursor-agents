# Design system

Status: accepted

Visual language for flow previews and for the later UI. Follows the locked **P-frontend-style** bullet: Tailwind CSS 4. It does not choose a stack row. Feature HTML composes the `ds-*` classes in [`theme.css`](theme.css) and does not add a color, a type size, a radius, a spacing step, or a one-off class.

`theme.css` is the only source. It is a Tailwind CSS 4 stylesheet: `@import "tailwindcss"`, one `@theme` block, and `@layer components`. A Vite app copies that file into the CSS entry. React components use the same `ds-*` class names. Later polish changes `@theme` values. Feature pages do not restyle themselves.

## Tokens

Color roles. Soft fills are the tint behind a badge, a callout, or a toast.

| Token | Tailwind utility | Value |
|-------|------------------|-------|
| canvas | `bg-canvas` | `#f1f5f9` |
| surface | `bg-surface` | `#ffffff` |
| ink | `text-ink` | `#0f172a` |
| muted | `text-muted` | `#64748b` |
| line | `border-line` | `#e2e8f0` |
| brand | `bg-brand` `text-brand` | `#0f766e` |
| brand-hover | `bg-brand-hover` | `#115e59` |
| brand-soft | `bg-brand-soft` | `#ccfbf1` |
| brand-fg | `text-brand-fg` | `#ffffff` |
| danger | `text-danger` `bg-danger` | `#b91c1c` |
| danger-soft | `bg-danger-soft` | `#fee2e2` |
| ok | `text-ok` | `#047857` |
| ok-soft | `bg-ok-soft` | `#d1fae5` |
| warn | `text-warn` | `#b45309` |
| warn-soft | `bg-warn-soft` | `#fef3c7` |
| font sans | `font-sans` | Segoe UI, system-ui, sans-serif |
| font mono | `font-mono` | ui-monospace, Cascadia Mono, Consolas, monospace |
| frame shadow | `shadow-frame` | soft slate shadow |

Type scale. Page chrome uses the same four steps.

| Step | Class | Size |
|------|-------|------|
| kicker | `ds-type-kicker` | `text-xs`, uppercase, brand |
| title | `ds-type-title` | `text-lg`, semibold |
| body | `ds-type-body` | `text-sm` |
| caption | `ds-type-caption` | `text-xs`, muted |

Spacing is four steps. A fifth step is a Tokens edit. Shell margins on the page chrome stay on the Tailwind scale.

| Step | Utility | Use |
|------|---------|-----|
| 2xs | `gap-ds-2xs` | Label to control, inside `ds-field` |
| xs | `gap-ds-xs` | Between buttons, in `ds-dialog-footer` and `ds-actions` |
| sm | `gap-ds-sm` `pb-ds-sm` `py-ds-sm` | Between fields. Header to body, and body to footer |
| md | `px-ds-md` `pt-ds-md` `pb-ds-md` | Horizontal padding of a dialog region and of a table cell. Dialog outer top and bottom |

Table row rhythm is `py-ds-xs` on `th` and `td`. Column rhythm is `px-ds-md`. Tables use `border-collapse` and have no gap between columns.

## Components

Each row is one component. [`catalog.html`](catalog.html) renders every variant. A name in this table is not the design until the catalog shows it. A feature page uses the class. It does not copy the utility list into the page.

| Component | Class | Use |
|-----------|-------|-----|
| App shell | `ds-shell` `ds-nav` `ds-main` | Every preview page |
| Logo | `ds-logo` `ds-logo-mark` `ds-logo-wordmark` | Mark plus word. Until a brand file exists, the mark is the placeholder SVG in the catalog |
| Nav link | `ds-nav-link` | Catalog and feature flows. `aria-current="page"` on the open page |
| Notice | `ds-banner` | One line: this is a flow preview, and the product UI uses Tailwind CSS 4 |
| Preview metadata | `ds-meta` `ds-meta-row` `ds-meta-label` `ds-meta-value` `ds-meta-link` `ds-meta-mono` | Block after `ds-banner` on every preview page. Rows: module code and name, feature id and title on feature pages, preview path, `P-frontend-style`, relative links to spec sources, and the split: `feature.md` wins on screens and flow, this design system wins on tokens and components |
| Title block | `ds-kicker` `ds-title` `ds-lead` | Page heading below the metadata block. Same sizes as the type scale |
| Flow step | `ds-step` | Switches frames. `aria-current="step"` on the open frame |
| Frame | `ds-frame` | One screen. `ds-frame-wide` when the screen holds a table |
| Frame title | `ds-frame-h` `ds-frame-sub` | Screen heading |
| Field | `ds-field` `ds-label` | One control. The gap inside the field is 2xs. Do not add a margin on the field |
| Text input | `ds-input` | Height `h-9`, full width of the dialog body. Error adds `ds-input-error` and `ds-error` |
| Dropdown | `ds-select` | Same height, border, type size, and width as `ds-input` |
| Textarea | `ds-textarea` | Same border, type size, and width as `ds-input` |
| Hint | `ds-hint` | Helper under a field |
| Checkbox | `ds-check` | A choice in a list the screen already asks for |
| Actions | `ds-actions` | The buttons of one screen. Gap is xs |
| Button | `ds-btn-primary` `ds-btn-secondary` `ds-btn-ghost` `ds-btn-danger` | Intent. Add `ds-btn-sm`, `ds-btn-md`, or `ds-btn-lg`. With no size class the intent is md. Disabled adds `ds-btn-disabled` on the same element |
| Table | `ds-table-wrap` `ds-table` | Cell padding is the column and row rhythm. `ds-table-actions` on the action column, end-aligned, same padding |
| Pagination | `ds-pagination` `ds-page-btn` | Under a table. `aria-current="page"` on the open page |
| Empty | `ds-empty` | A table or list with no rows |
| Badge | `ds-badge-ok` `ds-badge-danger` `ds-badge-warn` `ds-badge-muted` | A status the feature already names |
| Callout | `ds-callout-ok` `ds-callout-danger` `ds-callout-info` | Inline message inside a frame. The client-safe `message` from `api_contract.md` |
| Toast | `ds-toast` `ds-toast-ok` `ds-toast-danger` `ds-toast-info` | A transient notice. Not a callout |
| Dialog | `ds-dialog` `ds-dialog-header` `ds-dialog-title` `ds-dialog-sub` `ds-dialog-close` `ds-dialog-body` `ds-dialog-footer` | Header, then a body of fields, then a footer. Footer buttons align to the end. The main action is last. A confirm with no fields omits the body |
| Icon | `ds-icon` | One size (`size-4`) and one stroke. The set is add, edit, delete, search, close, and warning. The SVG lives in the catalog. A feature page reuses that SVG |
| Spec | `ds-spec` | Reviewer line: feature id, node, operation, source section. Not product UI |

A missing group is added here, in `theme.css`, and in `catalog.html` first. That edit is the Components section. A feature page does not invent `bg-*`, `text-*`, `border-*`, or a margin on a field.

## Preview

Open [`catalog.html`](catalog.html) in a browser. It loads `@tailwindcss/browser@4` and inlines this folder's `theme.css` inside `<style type="text/tailwindcss">`. That browser build cannot `@import` a local file.

### Naming and layout

One module job owns one folder `<Mxx>-<slug>/`. Flow previews live in `ui-preview/`. Each feature is a folder named with the English feature id only: `ui-preview/<id>/`. Do not prefix the folder with the module code; the parent folder already identifies the module. The module hub is `ui-preview/index.html`. `ui-preview/<id>/index.html` is the scenario map. Each other file is one screen, in short English kebab-case (`sign-in.html`, `roles.html`). States of that screen stay in the same file.

Every preview page places `ds-banner`, then one `ds-meta` block, then `ds-kicker` / `ds-title` / `ds-lead`. Files inside `ui-preview/<id>/` link to `../../features/<id>/feature.md`, `../../module_overview.md`, and the project gates under `../../../` when those files exist. The module hub stays one level shallower. The **Feature** row names the job feature id and the feature title from `feature.md`. The **Spec** row states that `feature.md` wins on screens, fields, and flow, and that this design system wins on tokens and components. The module `index.html` omits the feature row and describes the `ui-preview/<id>/` pattern instead.

Feature flows for this sample:

- [`../M01-auth-rbac/ui-preview/auth/index.html`](../M01-auth-rbac/ui-preview/auth/index.html) — sign-in, change password, sessions
- [`../M01-auth-rbac/ui-preview/permission/index.html`](../M01-auth-rbac/ui-preview/permission/index.html) — roles, assignment, permission check

`ui-preview/<id>/index.html` opens with a usage-scenario strip (`ds-steps` / `ds-step`) in dependency order. Each step links to its screen file. That file is **screen-complete** for the step: list, create, edit, delete confirm, detail, empty, validation, toast or banner, each as its own `ds-frame` inside the file, with concrete labels and sample data. Sample rows continue from one screen file to the next. A step the feature does not name is a gap on the strip and has no file. Each frame cites the scenario step and the feature section it came from. Fields and messages come from that feature and from `api_contract.md`. The on-screen error text is the client-safe `message`. The code and the implementer meaning stay in `ds-spec`.

A dialog on a screen file uses the header, body, and footer classes. A table uses `ds-table` and does not set its own cell padding. Buttons pick a size class when the screen needs sm or lg.

While `Status` is `open`, edits update `catalog.html` and `main-layout.html` only; feature previews sync after you accept the design system and choose sync on the host form. The host records what changed in `sync_plan`. Targeted sync pastes `theme.css` for token or component-style edits, renames classes when only names changed, updates icons from the catalog when the icon set changed, and rewrites only the affected component subtrees when structure changed. Choose full markup sync on the form when you want every page aligned like the catalog. Screens, fields, and sample data stay as in `feature.md`. Tailwind pages paste `theme.css`. They do not link it. `feature.md` wins on screens and flow. This file wins on tokens and components.

The post-login chrome is not chosen here. [`../C-main-layout/main-layout.html`](../C-main-layout/main-layout.html) is the contextual mock: sidebar, top bar, and sample content. Every post-login file in a feature folder copies that sidebar and top bar. Sign-in stays outside it.

The product UI is built later on React 19, Vite 6, and Tailwind CSS 4. It maps these `ds-*` classes and these `@theme` tokens. This HTML is the flow and the component inventory.
