# Main layout proposal

Temporary file. It exists only while the regions, navigation, and context sections are still being chosen. When every section is pending, the host writes `C-main-layout/main-layout.md` and `C-main-layout/main-layout.html` for review and deletes this file.

Kept in the example folder so the path is visible. A completed project no longer has this file.

Follows the accepted design system. Does not choose a stack row or a new color.

## Regions

Status: pending
Recommend a left sidebar, a top bar (page title, language, signed-in user), and one content area under the top bar. Feature frames go only in that content area.
Reject a header-only page with no sidebar, because the post-login app in this product is a menu plus a content column.

## Navigation

Status: pending
Recommend illustrative items Home and Settings, with Home current on the mock. Active, stacked-on-narrow, and a later per-module add. Do not lock the real information architecture before modules exist.
Reject a menu that lists every future feature now. Those names do not exist yet, and a wrong label would be treated as a spec.

## Context

Status: pending
Recommend one HTML page, `main-layout.html`, with sample cards and a sample table in the content area. The banner says the figures are samples and are not a feature spec. Pre-login screens stay off the page.
Reject an empty content slot. The page is a contextual mock, and an empty frame cannot be reviewed as the app after login.
