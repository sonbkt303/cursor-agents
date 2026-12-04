# Scratch scripts

One-off scripts written to apply a single edit during a pipeline run go here.

Delete the script in the same turn it exits successfully, and delete any `__pycache__` or `.pyc` that run created. A script that fails stays until the corrected run succeeds, then delete it the same way.

`tools/serve_ui_preview.py`, `tools/convert_md_to_docx.py`, `tools/extract_inputs.py`, `scripts/setup.ps1`, `scripts/setup.sh`, and every file under `artifacts/` stay. A script a later run will call gets a stable name directly under `tools/`. When reuse is unclear, ask first.

This note stays. It is not a run script.
