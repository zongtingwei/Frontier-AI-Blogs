---
article_id: 8376763a93c9b7b6963b
source_content_hash: a327481aa31c6f3607466502481489a8b949292f79482ced048b598c15694174
source_summary_hash: d327afd78cea75a4a9b84a9f1086286f89fad2a736354277a2dcd4eda92c813e
generated_at: '2026-11-16T12:44:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: requiring explicit authorization when third-party sites request access
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:30+00:00'
  input_hash: 0508cf76da2cd17cc926342f2c88e2d1f2da77f5296ce573df2ef4b0a9f67b8c
---

# Enhanced Third-Party Access Protection for Google Sheets

This blog announced that starting September 14, 2016, third-party sites requesting access to Google Sheets content via the Google Visualization API or Google Query Language would require explicit user authorization. For many developers the change would be transparent, but others may need to modify their code to continue reading spreadsheet data, with technical details available in the Google Charts API documentation.

## Practical use

Alerts developers using the Visualization API or Query Language to read spreadsheet data to review and adjust their authorization flows before the September 14, 2016 enforcement; questions could be raised in the Google Docs forum or on Stack Overflow.

## Evidence and limitations

A 2016 official developer announcement describing API authorization requirements at that time; transparent for most developers and relevant only to those reading Sheets data via the affected APIs.

[Source](https://workspaceupdates.googleblog.com/2016/08/google-sheets-enhanced-third-party-access-protection.html)
