---
article_id: efe4b188a27237cb8093
source_content_hash: 026881c465ac33c2d35e04292566edf2f092b16a60b43a0331bdaab64b70feba
source_summary_hash: f2e600568e0dbac0f067439251b5b1c8c3539fc528f1037064c99766303a11a9
generated_at: '2026-11-16T11:44:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When using client-side encryption for Calendar events, your event description,
  attachments, and Meet data is encrypted before it reaches Google servers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:31+00:00'
  input_hash: 8d74737fc6d65f9c5c7538497ebda1c798bc07c6d8fb24e1219c624cd136a256
---

# Client-Side Encryption for Google Calendar Is Generally Available on Mobile

Client-side encryption for Google Calendar became generally available on Android and iOS for eligible Workspace editions. With it enabled, event descriptions, attachments, and Meet data are encrypted before reaching Google servers, while the organization controls the encryption keys and the identity service used to access them; event titles, times, and guests remain under standard encryption.

## Practical use

Administrators can configure mobile Calendar client-side encryption for organizations with data-sovereignty or compliance requirements, and users can enable encryption from the shield icon when creating an event. The feature is suited to calendar collaboration that requires organizational control over keys and the identity provider.

## Evidence and limitations

The blog says the feature was off by default and limited to Enterprise Plus, Education Standard, and Education Plus. Android was available at the time, while iOS rollout began July 7, 2023; users must be signed in with the identity provider, and administrators must configure client IDs and redirect URLs for Android and iOS clients.

[Source](https://workspaceupdates.googleblog.com/2023/07/client-side-encryption-for-google-calendar-on-mobile.html)
