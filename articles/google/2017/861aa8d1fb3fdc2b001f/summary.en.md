---
article_id: 861aa8d1fb3fdc2b001f
source_content_hash: d612e5a244c32e71d53a80cb420b29fb6942b62f66c450dc755c17fa4e840545
source_summary_hash: 298ec4f8003386dbb3bd33b505f442e460f25a7b64b931bbbccf8fe82bf9ba09
generated_at: '2026-11-16T12:43:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: approve templates and modify template settings in the Admin console,
  but not the authority to change other
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:54+00:00'
  input_hash: 5b56318e08ea0a2326868b2207ab17852520e9cdfc25fe9b4416d738bbab6c38
---

# New Admin Privilege for Managing Custom Templates in Docs, Sheets, Slides, and Forms

The blog introduces a separate Docs Templates privilege for managing custom templates in G Suite. Previously, template management required the full Drive and Docs privilege; the new privilege allows admins to approve templates and modify template settings in the Admin console, but not to change other Drive, Docs, Sheets, Slides, or Forms settings. Admins retaining the full Drive and Docs privilege can continue managing templates.

## Practical use

Helps admins delegate template moderation with finer-grained permissions, scaling template management without exposing sensitive admin settings.

## Evidence and limitations

The privilege was available only to G Suite Business, Education, and Enterprise editions at the time; the blog dates to February 2017, and current privilege structures should be checked in official documentation.

[Source](https://workspaceupdates.googleblog.com/2017/02/a-new-admin-privilege-for-managing.html)
