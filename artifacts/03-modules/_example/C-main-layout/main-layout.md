# Main layout

Status: accepted

Post-login contextual mock for every module of this project. Tokens and components come from [`../B-design-system/design-system.md`](../B-design-system/design-system.md). Open [`main-layout.html`](main-layout.html) to review the page. Sample numbers and rows in the main area are context. They are not a feature spec.

Sign-in, password reset, and any other screen shown before a successful login are not on this page. `ui-preview/auth/` stays outside this chrome. A post-login preview such as `ui-preview/permission/` copies the sidebar and the top bar into every file in that folder and draws the feature in the content area.

## Regions

Sidebar on the left, top bar across the content column, main area under the top bar. The sidebar holds the logo and the menu. The top bar holds the page title and the utility cluster: language, then the signed-in user. The main area is the only place a feature page draws its frames.

Narrow screens stack the sidebar above the content. The design system does not yet have a collapsed-sidebar class. That state is a design-system edit, not a class added on this page.

## Navigation

Illustrative items, plus the module that was added after M01 was locked.

| Item | Source | Current on this page |
|------|--------|----------------------|
| Home | illustrative | yes |
| Users and access | M01, added | no |
| Settings | illustrative | no |

`layout.nav_asked` records M01 as `added` with the label `Users and access`. A later module is asked once. Adding or renaming an item updates this table and the menu in `main-layout.html` only. It does not redraw a flow preview.

## Context

`main-layout.html` fills the main area with three sample cards and one sample table so the chrome can be judged in context. The banner on that page says the figures are samples. A feature does not inherit those cards. `feature.md` remains the spec for every flow preview.
