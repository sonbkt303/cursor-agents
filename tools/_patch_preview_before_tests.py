# Temporary patcher. Deleted after the preview-before-tests gate lands.
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def sub(rel, old, new):
    p = root / rel
    text = p.read_text(encoding="utf-8")
    n = text.count(old)
    if n != 1:
        raise SystemExit(f"{rel} count {n}\n---\n{old[:300]}")
    p.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")
    print("ok", rel)


roc = "skills/module-design-orchestrator/references/pipeline/role-output-contract.md"
sub(
    roc,
    "- **Must not**: Change frames, fields, labels, or flow copy except for required class renames. Edit `feature.md` or `theme.css`",
    "- **Must not**: Change frames, fields, labels, or flow copy except for required class renames. Edit `feature.md` or `theme.css`. Add those ids to `tests.stale`",
)
sub(
    roc,
    "- **When**: `interactive.next_role` is `test_draft` and `tests.selected` lists one or more ids",
    "- **When**: `interactive.next_role` is `test_draft` and `tests.selected` lists one or more ids. The host reaches this role only after the preview gate is settled",
)
sub(
    roc,
    "10. **After design finals**: `mod_layout_nav_add` when the layout is accepted and this module is not in `layout.nav_asked`, then `mod_ui_preview` when the design system is accepted and a preview candidate remains, then `mod_ui_review`. Then `mod_test_scenarios` when a test candidate remains, then `mod_test_review` after the test draft. Skip a form when its candidate list is empty",
    "10. **After design finals**: `mod_layout_nav_add` when the layout is accepted and this module is not in `layout.nav_asked`, then `mod_ui_preview` when the design system is accepted and a preview candidate remains, then `mod_ui_review` while a folder is not yet in `ui.delivered`. Then `mod_test_scenarios` only when the preview gate is settled and a test candidate remains, then `mod_test_review` after the test draft. The preview gate is settled when the design system is not `accepted`, or every in-scope id is in `ui.skipped` or in `ui.delivered` and not in `ui.stale`. Do not ask tests while a preview review is still open. A redraw does not mark tests stale. Skip a form when its candidate list is empty",
)

con = "skills/module-design-orchestrator/references/pipeline/consistency.md"
sub(
    con,
    "| `ui` | Add the feature ids to `ui.stale` and drop them from `ui.delivered`. If a feature of the same id is still queued, wait until the new `feature.md` exists, then ask `mod_ui_preview` |",
    "| `ui` | Add the feature ids to `ui.stale` and drop them from `ui.delivered`. Do not add the id to `tests.stale` from this row. If a feature of the same id is still queued, wait until the new `feature.md` exists, then ask `mod_ui_preview` |",
)
sub(
    con,
    "| `tests` | Add the feature ids to `tests.stale` and remove them from `tests.skipped`. If a feature of the same id is still queued, wait until the new `feature.md` exists, then ask `mod_test_scenarios` |",
    "| `tests` | Add the feature ids to `tests.stale` and remove them from `tests.skipped`. If a feature of the same id is still queued, wait until the new `feature.md` exists and that preview is settled, then ask `mod_test_scenarios`. A change that does not rewrite `feature.md` does not add the id to `tests.stale` |",
)

ug = "skills/module-design-orchestrator/references/pipeline/USER-GUIDE.md"
sub(
    ug,
    "17. If a selected feature has no `test_scenarios.md`, the same reply asks whether to write test cases. Skip records those features and does not ask them again.",
    "17. Test cases are the last step. The reply asks only after you accept the preview, you skip drawing, or the design system was deferred. It does not ask while a preview is still open. A redraw that only changes HTML does not mark the test file stale. A wrong business flow goes back to the feature file. The test question waits until that file is written again and the new preview is accepted or skipped. Skip records those features and does not ask them again.",
)
sub(
    ug,
    "A locked feature that still has no `test_scenarios.md`, and was not skipped, is asked before that stop.",
    "A locked feature that still has no `test_scenarios.md`, and was not skipped, is asked before that stop only after its preview is accepted or skipped, or the design system was deferred. If the preview is still open, that question comes first.",
)

gl = "skills/module-design-orchestrator/references/pipeline/role-glossary.md"
sub(
    gl,
    "[user: test scenarios, when a locked feature has no test file]",
    "[user: test scenarios, only after that feature's preview is settled]",
)

rd = "skills/module-design-orchestrator/references/pipeline/README.md"
sub(
    rd,
    "After a feature file is locked, the user is asked whether to write `test_scenarios.md` when that file is still missing.",
    "After a feature file is locked, the flow preview is accepted or skipped, and only then is the user asked whether to write `test_scenarios.md` when that file is still missing.",
)

orch = "agents/orchestrator.md"
sub(
    orch,
    "the flow-preview question, and the test-scenario question after design finals.",
    "the flow-preview question, and the test-scenario question only after the preview gate is settled.",
)
sub(
    orch,
    "On test_draft, require one observable outcome per scenario, one design operation per card, from `feature.md`.",
    "On test_draft, require one observable outcome per scenario, one design operation per card, from `feature.md`. Do not open test_draft while a preview is unaccepted. A redraw does not mark tests stale.",
)

usage = "USAGE.md"
sub(
    usage,
    "Sau khi `feature.md` đã chốt, form hỏi có viết kịch bản test hay không.",
    "Sau khi UI preview đã khớp, đã bỏ qua, hoặc design system được để sau, form mới hỏi có viết kịch bản test hay không. Đó là bước cuối.",
)
sub(
    usage,
    "`technical_overview.md` → draft overview + feature → review → `artifacts/03-modules/<Mxx>-<slug>/`, rồi hỏi viết `test_scenarios.md`",
    "`technical_overview.md` → draft overview + feature → review → `artifacts/03-modules/<Mxx>-<slug>/` → UI preview → rồi hỏi viết `test_scenarios.md`",
)
sub(
    usage,
    "sau khi chốt có thể viết `test_scenarios.md`",
    "sau khi UI preview khớp hoặc bỏ qua có thể viết `test_scenarios.md`",
)

sub(
    "artifacts/README.md",
    "`test_scenarios.md` is added after the user accepts the test question.",
    "`test_scenarios.md` is added last, after the flow preview is accepted or skipped and the user accepts the test question.",
)
sub(
    "skills/module-design-orchestrator/references/pipeline/artifact-layout.md",
    "- `features/<id>/test_scenarios.md` — after the user accepts the test draft",
    "- `features/<id>/test_scenarios.md` — last, after the preview is accepted or skipped and the user accepts the test draft",
)
sub(
    "artifacts/03-modules/_example/README.md",
    "| Main flow, minor flow, edge case for one locked feature | `features/<id>/test_scenarios.md` after the test question |",
    "| Main flow, minor flow, edge case for one locked feature | `features/<id>/test_scenarios.md` after the preview is accepted or skipped |",
)
sub(
    "templates/feature-design-template.md",
    "Sau khi file này được chốt, nếu `features/<id>/test_scenarios.md` chưa có, pipeline hỏi user có viết test case không.",
    "Sau khi file này được chốt và UI preview của feature đã được duyệt hoặc bỏ qua, nếu `features/<id>/test_scenarios.md` chưa có, pipeline hỏi user có viết test case không. Đó là bước cuối.",
)
sub(
    "templates/test-scenarios-template.md",
    "Câu hỏi sau khi chốt design nằm ở `skills/module-design-orchestrator/references/pipeline/user-question-pack.md`, mục **Test scenarios**.",
    "Câu hỏi nằm ở `skills/module-design-orchestrator/references/pipeline/user-question-pack.md`, mục **Test scenarios**. Nó chạy sau khi UI preview đã khớp, đã bỏ qua, hoặc design system được để sau.",
)
sub(
    "agents/writer-agent.md",
    "When the prompt names `templates/test-scenarios-template.md`, write `features/<id>/test_scenarios_draft.md` or `features/<id>/test_scenarios.md` and do not edit `feature.md`.",
    "When the prompt names `templates/test-scenarios-template.md`, write `features/<id>/test_scenarios_draft.md` or `features/<id>/test_scenarios.md` and do not edit `feature.md`. The host asks for this file only after that feature's preview is settled. Read `feature.md`, not the HTML. A redraw of the preview does not change this file.",
)

print("rest done")
