---
article_id: 99044e98a30238e350e0
source_content_hash: 8404ab58a2a4cd54299295cf377c88196eb45acba1b38298b158f73f4635955a
source_summary_hash: 6258503b61e83e8071ae2bd7f4de3beabcf6c765ff41191c61894f0a3f71a85a
generated_at: '2026-11-16T11:33:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We are introducing updates to the logic and parameter support for a
  targeted set
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:27+00:00'
  input_hash: 5b9a9b52ac0b1c5ab7b6ce3e3471a5971b642b1e81878ba6d7b7882d1737ba38
---

# Google Sheets updates error reporting, parameter support, and calculation logic for selected functions

The blog described updates to selected Google Sheets functions: HYPERLINK, VALUE, T.TEST, and others would more accurately surface underlying errors such as broken URLs and zero-variance denominators, avoiding concealed data issues. HYPGEOM.DIST, NORM.S.DIST, LOGNORM.DIST, and other functions gained parameter support to improve compatibility with imported spreadsheets, while CUMIPMT, FREQUENCY, and others received calculation logic changes intended to make results more precise and predictable.

## Practical use

Helps spreadsheet maintainers identify function categories to prioritize when troubleshooting complex spreadsheets, importing external files, and checking formula results.

## Evidence and limitations

Only selected functions were affected. The post did not enumerate the new parameters or calculation rules or provide quantitative validation. At the time, the updates were offered to Workspace customers and personal accounts, with no administrator or user setting.

[Source](https://workspaceupdates.googleblog.com/2026/03/greater-control-and-error-visibility-for-Google-Sheets-formulas.html)
