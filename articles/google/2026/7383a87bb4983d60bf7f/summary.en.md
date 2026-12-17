---
article_id: 7383a87bb4983d60bf7f
source_content_hash: 18606381e0ca28a2b8ce7273d35ab8eca6ebed3c82ba1bcfdfb0d86cd8879761
source_summary_hash: 058c15466aa6e07f10372a461d775e08ee1431a29c1086b52559c9e2efa04970
generated_at: '2026-12-16T12:53:48+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Compact form support also comes with enhanced Microsoft Excel import
  compatibility
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:48+00:00'
  input_hash: 181600f600696b4d59bca11709e12a3a0ec9fab76b969946fe562863b7db7f22
---

# Compact form layout for pivot tables in Google Sheets

Google Sheets added compact form layout for pivot tables, nesting all row fields in one column with indentation and inline expand/collapse controls to reduce horizontal scrolling in multi-level tables. Outline form continued to place each row field in its own column. Excel import compatibility was also improved so compact layouts were preserved on import instead of converted to outline form, and maintained when exported back to Excel.

## Practical use

Users could display multi-level pivot tables in less horizontal space and preserve their structure when moving files between Sheets and Excel, reducing manual layout repairs.

## Evidence and limitations

Gradual rollout of up to 15 days began October 22, 2026 for Rapid Release domains and November 6, 2026 for Scheduled Release domains, so visibility varied by account. It was available to all Workspace customers and personal Google account users, with no admin control.

[Source](https://workspaceupdates.googleblog.com/2026/10/apply-compact-form-layout-for-pivot-tables-in-Google-Sheets.html)
