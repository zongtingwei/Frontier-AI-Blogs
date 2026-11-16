---
article_id: 0403d33030068147dbc2
source_content_hash: 827f76ac57ebd1a6f53d76f16315913e0983052aace3759894d7e6c42f46091f
source_summary_hash: 6ba5257bfd7c508d8400d5a329f4e4336267ee2d9c8085a271347fafec900ac5
generated_at: '2026-11-16T11:34:56+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The formula's range automatically expands and contracts as you add
  or remove rows from your table
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:01+00:00'
  input_hash: 0474fd089c38283979fa32ca16333093da516a52c4b5ca14a5d6e68d72368714
---

# Gemini names Google Sheets tables automatically to support dynamic references

The blog explained that after users accepted a “Convert to table” suggestion in Google Sheets, Gemini would automatically format the data as a table and generate a meaningful name, such as Project_Status. Table references could replace cell coordinates with table and column names and appear in formula autocomplete suggestions; adding or removing table rows automatically expanded or contracted formula reference ranges, reducing manual range maintenance.

## Practical use

This could help maintain project status or expense tables with frequently changing records, making summary formulas easier to read and reducing reference-range adjustments.

## Evidence and limitations

Users needed smart features and personalization enabled and an eligible subscription listed in the post; table suggestions were enabled by default and could be disabled in the Tools menu. Dynamic range updates do not guarantee correct formula logic or input data, and the post provided no evaluation of naming quality or calculation accuracy.

[Source](https://workspaceupdates.googleblog.com/2025/08/gemini-in-google-sheets-helps-you.html)
