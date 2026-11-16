---
article_id: 0c284e6659e28c036692
source_content_hash: 8d0990d6ad07b451a36464175c555e5064effe5a50d6f3987b91ca107542e8ed
source_summary_hash: c46d16d5ea0ccf045aeaee9f5700d894b85ef14babac56702bdc8a7d716649a9
generated_at: '2026-11-16T11:34:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Both functions are dynamic and will recalculate when a sheet is added,
  deleted, moved, or renamed
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:23+00:00'
  input_hash: a4968d9632531b214e68a59736a5122b128c9af3153f61fb7ae3b546820a9818
---

# Google Sheets adds the SHEET and SHEETS functions

The blog introduced two Google Sheets functions for calculations involving multiple sheets: SHEET(value) returned the sheet number associated with a specified name or reference, or the number of the sheet containing the formula when no argument was supplied; SHEETS() returned the total number of sheets in the spreadsheet. Both recalculated when a sheet was added, deleted, moved, or renamed. A gradual rollout to all Workspace customers and personal accounts was scheduled to start February 23, 2026, with up to 15 days for feature visibility.

## Practical use

Enables formulas to obtain sheet positions and total sheet counts in multi-tab spreadsheets, supporting calculations that update as document structure changes.

## Evidence and limitations

SHEETS() accepts no arguments, including sheet ranges; supplying an argument produces an error. The post provided no complex formula examples or performance evaluation.

[Source](https://workspaceupdates.googleblog.com/2026/02/two-new-functions-in-google-sheets.html)
