---
article_id: c98d8b161490da4c324a
source_content_hash: 1ac25f16aaa43c97ea00bc81492487ee7132c528fa45ec0a17dc292aa26a0ecd
source_summary_hash: d9742af2f2ca9d80b53d9eaec4bdf7a854f8f250cc3199781b29d75d75b83325
generated_at: '2026-11-21T03:17:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: core Workspace Studio execution and storage backends, including integrations
  with Gmail, Google Drive, Google Docs, Google Sheets, Google Calendar, Google Meet,
  and Google Chat
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:12+00:00'
  input_hash: fbdc60e1908dd69b510bcb331dcea4a70ae3c09856a57a9465d766b48bc1e452
---

# Google Workspace Studio support for Data Regions is now generally available

Google Workspace Studio now generally supports Data Regions, with its core execution and storage backends (including Gmail, Drive, Docs, Sheets, Calendar, Meet, and Chat integrations) following US or EU data region policies. Admins can use the Data Regions advanced setting in the Admin console to control whether users can access non-regionalized steps and generative AI features. If non-regionalized features are disabled, integrations that rely on multi-region processing (such as Google Tasks and Webhooks) and AI steps will be deactivated.

## Practical use

Admins can configure data region policies by domain, OU, or group to meet data residency compliance requirements in regulated industries such as finance, healthcare, and the public sector, and can audit regional compliance status via the Security Investigation Tool. The post lists feature coverage differences across editions (Business, Enterprise, Education, Frontline) and add-ons.

## Evidence and limitations

Coverage is limited to the US and EU regions only; disabling non-regionalized features also disables generative AI features, and both the Workspace Studio and Gemini in Workspace controls must be enabled for AI features to work. Edition availability and default settings should be checked against the official help documentation.

[Source](https://workspaceupdates.googleblog.com/2026/11/google-workspace-studio-support-for-Data-Regions-is-now-generally-available.html)
