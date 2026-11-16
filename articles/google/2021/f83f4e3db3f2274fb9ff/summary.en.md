---
article_id: f83f4e3db3f2274fb9ff
source_content_hash: 78f75520d96408f9dfee6ac4a0149bbc160cb9caa006f4060d4f401830b3b827
source_summary_hash: 1b04b9ea02e593a426238def81a89876314b20b56f7c44d8cdf59ca17dc2f230
generated_at: '2026-11-16T11:51:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: you can use Google Workspace Admin SDK Directory API to customize a
  per user language preference via the user create/update flow
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:51+00:00'
  input_hash: 7ba47a516fccf84e808654e725f923b43d0e074f92bf2f6a5a2b80e709925765
---

# Set User Language Programmatically with the Directory API

The blog introduced support for setting an individual user’s language preference during user creation or update through the Google Workspace Admin SDK Directory API. Previously, the Admin SDK allowed only one customer-level language setting for all users, which administrators or users could then change individually. The new capability was intended to simplify setup and management at scale.

## Practical use

Useful for automating user provisioning or bulk updates and assigning language preferences for different users with less manual administration.

## Evidence and limitations

The article does not list supported languages, field examples, or API-call limits. End users had no direct impact and no action was required.

[Source](https://workspaceupdates.googleblog.com/2021/12/use-api-to-set-user-language.html)
