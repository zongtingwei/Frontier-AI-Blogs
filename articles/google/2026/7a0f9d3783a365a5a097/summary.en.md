---
article_id: 7a0f9d3783a365a5a097
source_content_hash: c0a1e094f0cb39a4f68fc323130d8a6e1f30d441905474596572c7fcd6861e31
source_summary_hash: d9e38d8f4e83b631a382f7b0f992bd17cbb5fefbfc26dfdbaac87a1d2d985b61
generated_at: '2026-11-16T11:09:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: pause automatic recalculation, batch their edits, and trigger a sheet-wide
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:09+00:00'
  input_hash: 4a84861f6195a563b3a3c4a4aa842e529c01863516459ebf026311d4ec711b87
---

# New manual calculation setting in Google Sheets

Google Sheets introduces a manual calculation setting that lets editors pause automatic recalculation, batch edits, and trigger a sheet-wide update on demand. Cited use cases include uninterrupted high-volume data updates in formula-dense sheets, structured scenario modeling where variables are entered sequentially and recalculated once, and stabilizing volatile functions like random generators or live timestamps during analysis or presentations.

## Practical use

Helps users of complex, formula-heavy sheets avoid intermediate recalculations and keep values stable while modeling or presenting.

## Evidence and limitations

No admin control; feature is OFF by default, enabled via File > Settings > Calculation Settings; gradual rollout (up to 15 days) starting September 21, 2026 for both Rapid and Scheduled Release domains; available to all Google Workspace customers and Workspace Individual subscribers.

[Source](https://workspaceupdates.googleblog.com/2026/09/new-manual-calculation-setting-in-Google-Sheets.html)
