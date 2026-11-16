---
article_id: a3304c46fc3618348ac3
source_content_hash: 831b3500f2e19783d3ddfaf510459035c8bb38d693d6cde4392d6082afdbd8b9
source_summary_hash: 84f224259b425330b18f76dfb278efb423845eba274cb41890c15217afd1b503
generated_at: '2026-11-16T11:35:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: To ensure more domains and email addresses are properly recognized
  by these functions
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:44+00:00'
  input_hash: dd179546c00c4446c95f04080e1a449cfe2e72942ce3430b51c38b578c416d6c
---

# Google Sheets improves ISEMAIL and ISURL format recognition

The blog introduced changes to how Google Sheets evaluates ISEMAIL and ISURL so that properly formatted email addresses and URLs would more accurately return TRUE. Once fully rolled out, the update would affect both new and existing formulas. Google scheduled an extended rollout to Rapid Release and Scheduled Release domains beginning August 25, 2025, potentially taking more than 15 days for feature visibility, with no administrator or user setting to control it.

## Practical use

The update could improve email-address and URL format checks in spreadsheets; maintainers of existing validation workflows could check whether results from older formulas changed.

## Evidence and limitations

The source did not list newly recognized domains, detailed evaluation rules, or accuracy measurements, and did not claim to verify whether a mailbox or website was actually accessible. Announced availability included all Workspace customers, Individual subscribers, and personal Google account users.

[Source](https://workspaceupdates.googleblog.com/2025/08/improving-isemail-isurl-google-sheets.html)
