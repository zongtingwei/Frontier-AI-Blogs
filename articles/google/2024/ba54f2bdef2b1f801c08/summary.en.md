---
article_id: ba54f2bdef2b1f801c08
source_content_hash: 3ba890aedf089b26c9673f4f08eb768678201f858a63b6e5a4ef3ac623e3d595
source_summary_hash: 8d6121dd38203627962ecaf7c5abfc7118c0af0159f3b31c4e04ba91421c4038
generated_at: '2026-11-16T11:42:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We are making two improvements to the space creation flow in Google
  Chat
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:53+00:00'
  input_hash: 9255b2eb350edb64b740a8f9d63f63337512df67d4eeac275824d398c83d6e06
---

# Google Chat improves space creation with name deduplication and type settings

The blog says Google Chat will prevent users from creating or renaming a space to a name that already exists within the company domain. Spaces created through the Chat API will also be subject to this error beginning June 3, 2024. The updated creation flow lets users choose Collaboration or Announcements and then provides type-specific options such as adding members, sharing files, assigning tasks, managing permissions, and adding guidelines.

## Practical use

Teams can reduce confusion by using unique names and distinguish discussion spaces from one-way announcement spaces. Developers should handle the new duplicate-name error in Chat API apps before the stated deadline.

## Evidence and limitations

Existing spaces with duplicate names are not affected, and the blog states there is no admin control. Web rollout was staged across Rapid and Scheduled Release domains, while mobile availability was planned for the end of Q1 2024.

[Source](https://workspaceupdates.googleblog.com/2024/01/improving-space-creation-in-google-chat.html)
