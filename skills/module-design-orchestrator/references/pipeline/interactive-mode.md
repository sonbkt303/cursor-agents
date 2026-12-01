# Interactive mode (SSoT)

[`job-schema.md`](job-schema.md) | [`role-glossary.md`](role-glossary.md) | [`user-question-pack.md`](user-question-pack.md)

## Default

`execution_mode: interactive` is the **default**.

## Flow

```text
preconditions + hashes
  → [user: scope]
  → ModuleDesignJob
  → [platform proposal → user accept]   # only when platform.ready is false
  → [choice proposal → user answers]    # only when choices.resolved is false
  → A (drafts) → Checkpoint
  → V (review_report + per-file scores + module gate) → Checkpoint
  → [S when security.required and the gate would pass] → Checkpoint
  → [summary + user: approve / feedback] → Checkpoint
  → W (finals) → Checkpoint [done]
```

This skill is step 3 of 3. It starts only after business discovery and the technical overview are both `completed`. When **Next** is `done`, stop. Another module is a new job of this skill. Do not reopen an earlier stage unless the user asks to change the source.

Design feedback returns to A, then V, then S when required, then the user again. That path resets `retry.architecture` to 0. It edits the row that owns the decision. It does not open the choices form again and does not copy the value into a second file.

Source feedback writes `upstream_change_request.md` and stops. It does not call A.

## Per-turn rules

Emit **at most one** primary deliverable per turn:

| Turn | Output |
|------|--------|
| Start | Preconditions, both hashes, module list from mục 3 |
| Scope | Feature breakdown in the same message, then AskQuestion, then `job.yaml`, `index.yaml`, `## ModuleDesignJob`, `## Checkpoint` |
| Platform proposal | `platform_proposal.md` only |
| Platform accept | `platform_decisions.md` + `## Checkpoint` |
| Choice proposal | `choice_proposal.md` only |
| Choices answered | `job.yaml` `choices.*` + `## Checkpoint` |
| A | drafts + sync `job.yaml` + `## Checkpoint` |
| V | `review_report.md` + sync `job.yaml` (`review.*`) + `## Checkpoint` |
| S | `security_report.md` + `## Checkpoint` |
| User approve / feedback | Update `user_gate` + `## Checkpoint` |
| W | finals + remove drafts (unless keep) + `status: completed` + `## Checkpoint` |

Agents read files from disk. The host passes paths, both source hashes, the feature scope, and the latest feedback. It does not paste a styled final.

## User input: AskQuestion (mandatory in Cursor)

Do **not** stop at checkpoint text alone. Call Cursor **`AskQuestion`** per [`user-question-pack.md`](user-question-pack.md). Prompts and option labels are Vietnamese. Technical terms stay in English. Option `id`s stay English.

- Before the job file: project conflict if needed, then the feature breakdown, then scope. Do not mark scope resolved from a host guess
- When platform is open: accept or adjust the proposal
- When `choices.resolved` is false and the proposal has one or more rows: one question per open row. `Open: none` does not call AskQuestion
- After V (and after S when S ran): `## Tóm tắt`, then approve / feedback class / override / abort

Still emit `## Checkpoint` so job state is visible in the transcript.

## Checkpoint block (mandatory)

```markdown
## Checkpoint

**Mode**: interactive
**Job**: `<job_id>`
**Module**: `<Mxx> <slug>`
**Completed**: scope | platform | A | V | S | ...
**Next**: user_scope | platform | user_choices | A | V | S | user_review | W | done | blocked_on_source
**Scope**: <in_scope ids> · deferred <ids>
**Platform**: ready | open
**Choices**: resolved | open
**Source hashes**: business `<sha256>` · technical `<sha256>`
**Stale**: yes `<feature ids>` | no
**Review**: module `<n>` / 100 — gate `<PASS|FAIL|N/A>`
**Security**: `<verdict or skipped>`
**Producer retry**: `<retry.architecture>` / 2
**Awaiting**: ask_question | proceed

**User UI**: AskQuestion form (see user-question-pack.md)

**Disk**: Updated: `artifacts/03-modules/<Mxx>-<slug>/job.yaml`
```

## Bước tiếp theo (mandatory, after every checkpoint)

Emit this heading in the same user-visible message, after the checkpoint. Write it in the job `locale` (default Vietnamese). Technical terms stay in English: module, feature, draft, overview, gate, Resume.

Do not stop at `Next: A`. Say what that step produces, then say how the user starts it. One next step only.

When **Awaiting** is `ask_question`, the form is the next step. Tell the user to choose on the form. Do not also ask them to type a command.

When **Awaiting** is `proceed`, the host does not start the next role in this turn. Give this message, with `Output dir` filled from the job:

```text
@module-design-orchestrator
Use module-design-orchestrator.
Output dir: artifacts/03-modules/<Mxx>-<slug>
Resume from job.yaml.
```

| Next | Tell the user |
|------|----------------|
| `user_scope` | Chọn module hoặc feature trên form. Feature không chọn là deferred. |
| `platform` | Đọc proposal, rồi chọn Chấp nhận, Chỉnh, hoặc Dừng trên form. |
| `user_choices` | Đọc từng dòng còn mở. Chọn đề xuất, phương án kia, hoặc Để chưa chốt. Không hỏi lại runtime, database, API, hoặc cơ chế auth. |
| `A` | Architecture viết `module_overview_draft.md` và `feature_draft.md` cho từng feature in_scope. Gửi khối Resume ở trên. |
| `V` | Review chấm từng draft và module gate. Gửi khối Resume ở trên. |
| `S` | Security rà soát các feature identity và access. Gửi khối Resume ở trên. |
| `user_review` | Đọc `## Tóm tắt`, rồi chọn trên form: Duyệt và viết design, Góp ý design, Đổi technical overview, Đổi business overview, hoặc Dừng. |
| `W` | Writer ghi `module_overview.md` và `features/<id>/feature.md`. Gửi khối Resume ở trên. |
| `done` | Job này xong. Module khác là job mới: `@module-design-orchestrator` và mã module, ví dụ M02. |
| `blocked_on_source` | Sửa file nguồn nêu trong `upstream_change_request.md`, rồi gửi khối Resume ở trên. |

### Legacy text replies (fallback)

Only if `AskQuestion` cannot run:

- `Scope: M01 features: auth, permission` — resolve scope. Ids are the English file names
- `Accept platform` — copy the current proposal into accepted rows
- `Accept recommended choices` — copy every choice-proposal row as recommended
- `Adjust platform` — set `platform.ready` false, clear `choices.accepted`, set `choices.resolved` false, and return to the platform proposal. Use this to change runtime, database, API style, or the auth mechanism
- `Approve writer` — gate OK and proceed to W
- `Revise design: <feedback>` — retry A (does not increment `retry.architecture`)
- `Revise technical overview: <feedback>` — write the upstream request and stop
- `Revise business overview: <feedback>` — write the upstream request and stop
- `Proceed anyway` — set `override_threshold: true` and go to W
- `Abort` — stop; preserve the job

## Choices

When `platform.ready` is true and `choices.resolved` is false, the next A turn writes `choice_proposal.md` only. Questions and where each answer is stored: [`user-question-pack.md`](user-question-pack.md).

`Open: none` sets `choices.resolved: true` and `choices.for_features` to the current `in_scope` ids. No form. Next is the design turn.

Adding an `in_scope` feature that is missing from `choices.for_features` sets `choices.resolved` false. The next proposal lists only the new rows. Rows already in `choices.accepted` stay and are not asked again.

`Adjust platform` clears `choices.accepted`, sets `choices.resolved` false, and returns to the platform proposal.

## Retry

- Max **2** consecutive FAIL results that send work back to A (`retry.max_per_role`)
- A review FAIL and a security FAIL both increment `retry.architecture`
- Pass `review_report.md` **Re-review Criteria**, and security findings when those caused the retry, verbatim
- Design feedback sets `retry.architecture` back to 0, then A → V → S if required → user
- After 2 FAILs: stop, summarize, and AskQuestion with the Vietnamese `proceed_anyway` and `abort` labels from the review gate. Do not call A again until the user chooses

## Stale source

When `source.business_hash` or `source.technical_hash` changes:

1. Set `status: stale`
2. If this module's `Mxx` disappeared from mục 3, stop and say so. Do not invent a replacement module
3. Diff this module's 4.1 groups. List added, removed, and renamed ids in `stale.changed_features`
4. A removed group that already has `features/<id>/feature.md`: stop and AskQuestion `mod_remove_feature` before deleting that folder and its `feature_draft.md`
5. An added group becomes `deferred` until the user puts it in scope
6. A rewrites changed in-scope drafts and refreshes the module ER index, then V scores every draft from this run plus the module overview

## Resume after blocked_on_source

Stay blocked while both hashes match the job. When a hash changes and the user says resume, set `stale` and continue at A. If the section named in the upstream request is unchanged, say so and stay blocked.

## Batch mode

Same order. Still **pause** for unresolved scope, an open platform decision, unresolved choices, required security, or `require_user_approve` before W.
