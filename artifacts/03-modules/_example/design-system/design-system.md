# Design system

Status: accepted

Visual language for flow previews and for the later UI. Follows the locked **P-frontend-style** bullet: Tailwind CSS 4. It does not choose a stack row. Feature HTML composes the `ds-*` classes in [`theme.css`](theme.css) and does not add a color, a type size, a radius, or a one-off class.

`theme.css` is the only source. It is a Tailwind CSS 4 stylesheet: `@import "tailwindcss"`, one `@theme` block, and `@layer components`. A Vite app copies that file into the CSS entry. React components use the same `ds-*` class names. Later polish changes `@theme` values. Feature pages do not restyle themselves.

## Tokens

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
| font | `font-sans` | Segoe UI, system-ui, sans-serif |
| frame shadow | `shadow-frame` | soft slate shadow |

Spacing, control height, and radius stay on the Tailwind scale: `gap-2`, `gap-3`, `h-9`, `rounded-md`, `rounded-lg`, `text-sm`, `text-xs`. Do not invent a second spacing scale.

## Components

Each row is one component. The states on [`catalog.html`](catalog.html) are the allowed states. A feature page uses the class. It does not copy the utility list into the page.

| Component | Class | Use |
|-----------|-------|-----|
| App shell | `ds-shell` `ds-nav` `ds-main` | Every preview page |
| Nav link | `ds-nav-link` | Catalog and feature flows. `aria-current="page"` on the open page |
| Notice | `ds-banner` | One line: this is a flow preview, and the product UI uses Tailwind CSS 4 |
| Preview metadata | `ds-meta` `ds-meta-row` `ds-meta-label` `ds-meta-value` `ds-meta-link` `ds-meta-mono` | Zeplin-style block after `ds-banner` on every preview page. Rows: module code and name, feature id and title on feature pages, preview path, `P-frontend-style`, relative links to spec sources, and which file wins if the HTML disagrees |
| Title block | `ds-kicker` `ds-title` `ds-lead` | Page heading below the metadata block |
| Flow step | `ds-step` | Switches frames. `aria-current="step"` on the open frame |
| Frame | `ds-frame` | One screen. `ds-frame-wide` when the screen holds a table |
| Frame title | `ds-frame-h` `ds-frame-sub` | Screen heading |
| Field | `ds-field` `ds-label` `ds-input` | One input. Error adds `ds-input-error` and `ds-error` |
| Hint | `ds-hint` | Helper under a field |
| Actions | `ds-actions` | The buttons of one screen |
| Button primary | `ds-btn-primary` | The main action of the screen |
| Button secondary | `ds-btn-secondary` | The other action |
| Button ghost | `ds-btn-ghost` | Leave the screen |
| Button danger | `ds-btn-danger` | A destructive action the feature already names |
| Button disabled | `ds-btn-disabled` | Disabled state on the catalog |
| Table | `ds-table-wrap` `ds-table` | Rows the feature's contract returns |
| Empty | `ds-empty` | A table or list with no rows |
| Badge | `ds-badge-ok` `ds-badge-danger` `ds-badge-warn` `ds-badge-muted` | A status the feature already names |
| Callout | `ds-callout-ok` `ds-callout-danger` `ds-callout-info` | The client-safe `message` from `api_contract.md` |
| Check row | `ds-check` | A choice in a list the screen already asks for |
| Dialog | `ds-dialog` | Confirm a destructive action before it runs |
| Spec | `ds-spec` | Reviewer line: feature id, node, operation, source section. Not product UI |

A missing component is added here and in `theme.css` first. A feature page then uses it. A feature page does not invent `bg-*`, `text-*`, or `border-*` of its own.

## Preview

Open [`catalog.html`](catalog.html) in a browser. It loads `@tailwindcss/browser@4` and inlines this folder's `theme.css` inside `<style type="text/tailwindcss">`. That browser build cannot `@import` a local file.

### Naming and layout

One module job owns one folder `<Mxx>-<slug>/`. Flow previews live in `ui-preview/`. File names use the English feature id only: `ui-preview/<id>.html`. Do not prefix the file name with the module code; the parent folder already identifies the module. The hub page is `ui-preview/index.html`.

Every preview page places `ds-banner`, then one `ds-meta` block, then `ds-kicker` / `ds-title` / `ds-lead`. Feature pages link to `../features/<id>/feature.md`, `../module_overview.md`, and the project gates under `../../` when those files exist. The **Feature** row names the job feature id and the feature title from `feature.md`. The **Spec** row states that `feature.md` wins. `index.html` omits the feature row and describes the `<id>.html` pattern instead.

Feature flows for this sample:

- [`../M01-auth-rbac/ui-preview/auth.html`](../M01-auth-rbac/ui-preview/auth.html) — sign-in, rejected sign-in, issued tokens, change password, sessions, revoke
- [`../M01-auth-rbac/ui-preview/permission.html`](../M01-auth-rbac/ui-preview/permission.html) — roles, assignment, allow, deny

Each feature page is **screen-complete**: every user-visible surface the feature names (list, create, edit, delete confirm, detail, empty, validation, toast or banner) appears as its own `ds-frame` with concrete labels and sample data — not one sparse frame per flow step. Each frame cites the feature section it came from. Fields and messages come from that feature and from `api_contract.md`. The on-screen error text is the client-safe `message`. The code and the implementer meaning stay in `ds-spec`.

The product UI is built later on React 19, Vite 6, and Tailwind CSS 4. It maps these `ds-*` classes and these `@theme` tokens. This HTML is the flow and the component inventory.
