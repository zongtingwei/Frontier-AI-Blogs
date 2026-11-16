---
article_id: 7383a87bb4983d60bf7f
source_content_hash: 616f18bed3d276f28724c1c62ddb85a9026bbf8267b1cb25b2dd3c2f627a4ebc
source_summary_hash: f1713f89b3e82c011e34e9ef23e3e6c9c15f55b991852ee330d5b6f47657fa84
generated_at: '2026-11-16T08:44:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google Sheets now supports compact form layout for pivot tables, which
  keeps multi-level pivot tables readable
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:38+00:00'
  input_hash: bfd7262366281169480360cad28e736f15a04b723f1dd41d57ed9b42f30a0869
---

# Apply compact form layout for pivot tables in Google Sheets

Google Sheets adds a compact form layout for pivot tables: all row fields are nested in a single column with indentation and inline expand/collapse controls, reducing horizontal scrolling in multi-level pivot tables. Previously, Excel files with compact pivot tables were converted to outline form on import; imports now preserve the original layout, and exports back to Excel keep that structure. The feature rolls out gradually to Rapid Release domains from October 22, 2026, and to Scheduled Release domains from November 6, 2026, for all Workspace customers and personal accounts.

## Practical use

Helps users choose an appropriate pivot table layout and reduce horizontal scrolling in multi-level tables; it also keeps Excel files with compact pivot tables structurally consistent through import and export, avoiding layout changes.

## Evidence and limitations

Based on an official product update announcement from October 2026 reflecting the rollout plan at that time; there is no admin control option, and visibility may take up to 15 days to appear via gradual rollout.

[Source](https://workspaceupdates.googleblog.com/2026/10/apply-compact-form-layout-for-pivot-tables-in-Google-Sheets.html)
