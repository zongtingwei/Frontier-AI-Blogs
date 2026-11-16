---
article_id: 84bdbb18f296fedbdfb9
source_content_hash: cbc2eaf6c2fe2cff4bb3cfab03627f6fd59388123ae042b7288a84da7cd7464d
source_summary_hash: 22ee187fd436adbd17adec849bf0ef6a49743b372e67dfa51e245fe0a5bf927a
generated_at: '2026-11-16T12:42:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: apps to get and update a user’s Gmail display language
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:24+00:00'
  input_hash: 0b6ffdb78d5098a0c5f8be8402d28504f0636d95032c91e29d605ceae423b346
---

# New ways to manage language settings via the Gmail API

The blog announces new Gmail API methods for managing users' language settings: apps can get and update a user's Gmail display language within one API, for any user. These replace the update language settings method in the Admin SDK's Email Settings API, which was soon to be unavailable.

## Practical use

Admins and developers configuring Gmail accounts during migrations or onboarding can ensure correct display languages per account and tailor applications to the user's current language; a detailed migration guide from the Email Settings API is provided.

## Evidence and limitations

The features were already available for all domains and all G Suite editions, but OFF by default and enabled at the user level; the old Email Settings API was slated for shutdown.

[Source](https://workspaceupdates.googleblog.com/2019/05/new-ways-to-manage-language-settings-gmail.html)
