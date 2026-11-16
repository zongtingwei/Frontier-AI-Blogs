---
article_id: b6f43d839d33461c05b6
source_content_hash: c573ea56cef667d9e3f19e70ac983fb88d684aa53b9b23679f49ba92727baf23
source_summary_hash: 0dbab4361208b27660d45d909c9bda69947485de2aab403978dfd116f94d356d
generated_at: '2026-11-16T12:45:05+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: when you create links to shared Microsoft Office files stored in Drive,
  they will open directly
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:05+00:00'
  input_hash: b07dcc503e256eeaa0d2469cb024f78e2348570690b4ca3a6982f9f593ae6533
---

# Directly Open Office Files for Editing from Shared Links

The blog introduced a Google Drive update: compatible Microsoft Office files stored in Drive would open directly in Google Docs, Sheets, or Slides when accessed through shared links, instead of first opening in preview mode. The change was intended to help users begin editing and collaborating faster, and it also updated the alternateLink and webViewLink fields for shared links in the Google Drive API. The feature was enabled by default for end users and had no separate admin control.

## Practical use

Teams collaborating on Office files through shared links could use this to remove the preview step, while integrations using the Google Drive API could review handling of the updated link fields.

## Evidence and limitations

This is the 2021 official blog’s description of the rollout and does not provide additional tests of editing performance, collaboration outcomes, or file-type compatibility. Visibility depended on a gradual domain rollout, and the blog stated availability for Google Workspace and G Suite Basic and Business customers.

[Source](https://workspaceupdates.googleblog.com/2021/08/directly-open-office-editing-from.html)
