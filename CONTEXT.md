<!-- organization-workspace:begin -->
# agata-admin - working contract

One job: Public Streamlit landing page linking the Ágata apps, brand guide and canonical agate-bean logo

## Inputs
- Working/reference: `README.md`.
- Working/reference: `assets/brand/guide.json`.
- Working/reference: `scripts/make_logo.py`.

Load the selected task inputs, not the entire repository.

## Process
1. Inspect the task and existing diff; identify the source owner.
2. Edit the authoritative source, then generate only the affected outputs.
3. Run applicable checks and record actual results and source revisions.
4. Hand off affected consumers; distinguish local changes, publication, and any applicable approval.

### Configured commands
- From this repository root: `python -m unittest discover -s tests -v`.

Commands are documented, never executed by the workspace generator.

## Outputs
- `assets/brand/`.

## Check
Run the unit tests and inspect desktop/mobile in light and dark themes after presentation changes; after a logo change, confirm each app's assets/agata-bean.svg was updated; record the result.

An automated check writes a task-local `check.md` inside `tmp/` or beside its deliverable beginning with `pass` or `fail: <reason>`; a failure stops the next handoff.

Root files follow the [shared convention](../workspace/ROOT_FILES.md).
<!-- organization-workspace:end -->
