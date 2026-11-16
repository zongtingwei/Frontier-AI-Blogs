---
article_id: 44ab49c95a2274de8be3
source_content_hash: b3129e0cac47974afac940e6ae56eebeea8bebc9a6174edfa4f61b603ff359e5
source_summary_hash: cb3a4eac500a3e2d8560d00fe74d7c699da8fb4b042a23903afd76ad18ef73f1
generated_at: '2026-11-16T11:41:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Sheets will show a “Convert to dropdown chips” suggestion when you
  click into your data range
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:41:28+00:00'
  input_hash: e1dc23033d97d3fde456497d8c340224b4bea40ce01a576f2e0d44d6349c30ec
---

# Google Sheets Supports Bulk Conversion to Dropdown Chips

Google Sheets can convert a data range into dropdown chips in bulk. For a column containing values such as different project statuses, Sheets shows a “Convert to dropdown chips” suggestion after the range is selected, allowing preview and one-click conversion; users can also type “@” followed by “dropdown” to insert chips manually.

## Practical use

Tables containing status or category text can be standardized into selectable dropdown values without configuring validation cell by cell.

## Evidence and limitations

There is no administrator control. The blog described Rapid Release beginning May 7, 2024 and Scheduled Release beginning August 22, 2024, so visibility depended on staged rollout.

[Source](https://workspaceupdates.googleblog.com/2024/05/easily-convert-data-to-dropdown-chips-google-sheets.html)
