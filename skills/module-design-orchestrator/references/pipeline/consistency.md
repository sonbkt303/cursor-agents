# Consistency gate (SSoT)

After the user accepts a change that can move a shared identifier, compare the locked files and ask before the next question. The user chooses which layers to update. This pipeline does not rewrite a file the user did not choose.

Related: [`interactive-mode.md`](interactive-mode.md) | [`user-question-pack.md`](user-question-pack.md) | [`job-schema.md`](job-schema.md)

## When it runs

Run the scan in the same turn as the accept, before the next AskQuestion:

- The user confirms `platform_decisions.md`
- The user accepts or defers `api_contract.md`, `coding_conventions.md`, `B-design-system/design-system.md`, or `C-main-layout/main-layout.md`
- Writer finishes `module_overview.md` and `features/<id>/feature.md`

Do not scan after a test file is written, or after a flow preview is accepted. A preview that sends the business flow back to Architecture is scanned later, when Writer finishes the new `feature.md`.

Skip the form when the break list is empty. Continue at `consistency.resume_next`.

Skip the form when `consistency.expected` is true. A new origin sets `expected` back to false.

When `consistency.round` is already `consistency.max_rounds` (6) and a break remains, do not ask. List the remaining breaks, set `consistency.status` to `stopped`, and continue at `consistency.resume_next`. `Resume consistency` sets `round` to 0 and asks again.

## Origin

Store the accepted change on `index.yaml` `consistency.origin`: `layer`, `module`, `feature`, and a one-sentence `summary`. A new origin sets `round` to 0, `expected` to false, and clears `later`. `kept` stays. `resume_next` is the question this accept would have asked next (`user_contract_next`, `user_platform_next`, `user_design_system_next`, `user_layout_next`, `user_scope`, `user_layout_nav`, `user_ui`, `user_tests`, `done`, or the module question).

## What a break is

Compare identifiers and stored values. Do not compare prose.

A break is the same ID with two values, or a locked file that still names an ID the origin removed or renamed.

IDs are platform bullet IDs, API envelope fields, shared error codes, design-system component names, main-layout region names and menu labels, module IDs, entity names, table names, API paths, and event names. A test scenario ID is a break when it cites a flow, a column rule, or an error code the origin removed or changed.

Do not flag the origin file, a proposal file, or a deferred feature with no folder.

A module that mục 4 lists as depending on the edited module, and that has no folder yet, is `consistency.noted`. Name it in the message. Do not put it on the form and do not design it.

## Fingerprints

`layer|path|id|origin_value|other_value`

`kept` hides that exact pair on every later scan. `later` hides that pair until the next resume. A resume sets `consistency.asked_later` to false, so a `later` pair is asked again. A rescan inside the same loop does not.

## Form

List the breaks in the message, upper layer first. Then one question per layer that still has a break, then the exit question. Prompts are in [`user-question-pack.md`](user-question-pack.md).

`expected` does not apply any `now` answer from that form. Set `consistency.expected` true and `consistency.status` to `stopped`. Continue at `consistency.resume_next`.

Otherwise record each answer:

| Answer | Record |
|--------|--------|
| `now` | Those items `queued` |
| `later` | Fingerprints appended to `later`. Items `deferred`. `asked_later` true |
| `keep` | Fingerprints appended to `kept`. Items `kept` |

Increment `consistency.round` by 1. If nothing is `queued`, set `consistency.status` to `clear` and continue at `consistency.resume_next`.

## Apply order

Apply one queued layer per turn. Upper layer first:

`business`, `technical`, `platform`, `contract`, `conventions`, `design_system`, `layout`, `module`, `feature`, `ui`, `tests`

Set `consistency.status` to `applying`. One module per turn. Do not write a second module's draft in that turn.

| Layer | What sửa ngay does |
|-------|--------------------|
| `business`, `technical` | Write `upstream_change_request.md`. Set `blocked_on_source`. Do not edit those files. Other queued items wait |
| `platform` | Set each drifted row to `open` and `platform.ready` false. Leave every other row. Clear `choices.accepted` entries that cite a drifted row ID. Next role is `platform`. Do not reopen the API contract, conventions, or the design system from this row |
| `contract`, `conventions`, `design_system`, `layout` | Set that gate to `open` and only the drifted sections to `open`. Next role is that gate. A rewrites those sections. The host updates those sections of the review file. A `design_system` change updates `catalog.html` and `main-layout.html` in that turn, merges `design_system.sync_plan`, sets `previews_dirty` when feature preview folders exist, and does **not** edit feature `ui-preview/` until the user accepts the design system and answers `mod_ds_preview_sync`. A layout regions change also updates `main-layout.html` and, when the content area changed, marks post-login preview ids `ui.stale`. A navigation-only change updates the mock menu and does not mark `ui.stale`. The other sections stay |
| `module`, `feature` | Current module: `status: draft`, next role `A`, and only the named features (a module-layer item refreshes the overview and the features the break names). Add a rewritten feature that already has `test_scenarios.md` to `tests.stale`. Another module: set `consistency.handoff` to that module path and those feature ids, set that index row to `consistency`, and stop. Resume of that folder is the next turn |
| `ui` | Add the feature ids to `ui.stale` and drop them from `ui.delivered`. Do not add the id to `tests.stale` from this row. If a feature of the same id is still queued, wait until the new `feature.md` exists, then ask `mod_ui_preview` |
| `tests` | Add the feature ids to `tests.stale` and remove them from `tests.skipped` and from `tests.deferred`. If a feature of the same id is still queued, wait until the new `feature.md` exists and that preview is settled, then ask `mod_test_scenarios`. A change that does not rewrite `feature.md` does not add the id to `tests.stale` |

A feature or module rewrite then follows the existing path: A, V, S when required, the user, W. When that accept finishes, scan again.

## After the loop

`clear` means no open break remains. Continue at `consistency.resume_next`. Preview and test questions run only after this gate is `clear` or `stopped`.

A noted module is not a job. The done message may name it as not designed yet.
