---
article_id: 0116c239e47cb620a7f6
source_content_hash: aa76c9fa8f6fe941770ce8127d58b4646168ccab4db839a88d9b47582e5b612f
source_summary_hash: b1259abc8530ff6c18658bfa72d49d11c64ff2fdffd8b89d326003f9d11e3ad1
generated_at: '2026-11-16T12:56:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Add-ons can now programmatically create and manage these installable
  triggers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:39+00:00'
  input_hash: efc1cc975848a2628f0932d67a1c50bc321d51f1c142c21e892feb669d6f1438
---

# Installable Triggers in Add-ons for Google Docs and Sheets

Google Docs and Sheets add-ons can programmatically create and manage installable Apps Script triggers. Sheets add-ons support change, edit, open, and form-submit triggers, while Docs add-ons gain a new open trigger, enabling responses to actions such as form submissions and cell edits. The blog illustrates this with Yet Another Mail Merge sending email after a form submission.

## Practical use

Useful for adding event-driven behavior, form automation, authorized calls, and email workflows to add-ons.

## Evidence and limitations

Installable triggers behave somewhat differently in add-ons; the blog notes that “Summary of failures” emails are not sent. Detailed constraints require the historical documentation.

[Source](https://workspaceupdates.googleblog.com/2014/10/installable-triggers-in-add-ons-for.html)
