---
article_id: 0d203e770a0544d158c5
source_content_hash: d9c596580e2de6170687f0cca6960b56a9d5243ce0509ddabed77228b03b6810
source_summary_hash: e0664967fadeced2d7b9c69210f3fa9a509f0a5557cf32dc74e059894393241b
generated_at: '2026-11-16T11:46:19+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Sheets will now automatically use regional-specific decimal separators
  based on your spreadsheet's locale
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:19+00:00'
  input_hash: f805b0c17cc369df5d96056539dee6c6f5532c7a2356ab7897bf3fd8e877c3aa
---

# Google Sheets Adds Localized Formatting and Automatic Semicolon Detection

The blog announced two Sheets improvements. The decimal key on a numeric keypad now inserts the region-specific decimal separator determined by the spreadsheet locale, such as a comma in France. During CSV import, Sheets also autodetects semicolons as column separators, removing the need to enter a custom delimiter when commas are used for decimals.

## Practical use

Useful for cross-region collaboration and localized CSV processing, reducing manual delimiter changes and column-splitting errors.

## Evidence and limitations

The decimal separator depends on the spreadsheet locale. The announcement does not describe behavior for every legacy file or complex CSV edge case, and there is no administrator control.

[Source](https://workspaceupdates.googleblog.com/2023/02/expanding-power-of-google-sheets.html)
