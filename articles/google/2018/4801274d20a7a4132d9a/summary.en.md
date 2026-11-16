---
article_id: 4801274d20a7a4132d9a
source_content_hash: 3459bb1e7c1019c1b9337caed8662e44f3eb4aee71777a7bdb24dbe2812873b5
source_summary_hash: d377de40ed7e1417ce02b98f8575514223918011a284951306a7a9ae21319efc
generated_at: '2026-11-16T12:50:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This is a reminder that we’re planning to turn down the Email Settings
  API on October 16, 2019
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:55+00:00'
  input_hash: cb3181f4e95842775b27e5f923f650e105dbdee3672ec5f443cb5998148d80b0
---

# Email Settings API Scheduled to Shut Down on October 16, 2019

Google reiterated that the Email Settings API in the Admin SDK was scheduled to be shut down on October 16, 2019, after which all API requests would fail. It recommended migrating to the Gmail API, which replaced most endpoints, including Gmail delegation settings. At that time, Web Clips and General Settings had no Gmail API replacements, while a Language Settings replacement was planned for the first quarter of 2019.

## Practical use

Developers maintaining legacy administrative integrations could use the migration guide to move to the Gmail API and identify automation still dependent on deprecated endpoints.

## Evidence and limitations

The post specifically states that Web Clips and General Settings had no replacement and that Language Settings replacement was only planned. These timelines and capabilities are reported as they stood at the time.

[Source](https://workspaceupdates.googleblog.com/2018/10/email-settings-api-shutdown.html)
