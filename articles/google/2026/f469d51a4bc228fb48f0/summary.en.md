---
article_id: f469d51a4bc228fb48f0
source_content_hash: 751c7cccebc511a1994a6daad049865d2db2b765bac657b3ca41b4e30d7de40a
source_summary_hash: a4653d68f375c9a90c9e183aad6c48748751a418d4086eafb7126aa21621dcd6
generated_at: '2026-11-16T11:33:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: For the first time, users can compose and read these E2EE messages
  natively within the Gmail app
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:29+00:00'
  input_hash: 773b90ea11b958c3d51cf00f47bd1ab38af68d1ce0894ad263cc4c2f776f8236
---

# Gmail extends end-to-end encrypted email to Android and iOS

The blog introduced mobile end-to-end encryption for Gmail client-side encryption users, allowing encrypted messages to be composed and read directly in the Android and iOS Gmail apps without extra applications or mail portals. Appropriately licensed users could send encrypted messages to any email address: Gmail app recipients viewed them as inbox threads, while other recipients could read and reply through a browser; administrators first needed to enable mobile clients in the CSE administration interface.

## Practical use

Helps organizations assess mobile workflows for sensitive email, distinguish in-app reading from external browser access, and identify the administrative steps required before deployment.

## Evidence and limitations

At the time, eligibility required Enterprise Plus with the Assured Controls or Assured Controls Plus add-on; sending was not available to every Gmail user. Privacy, data-sovereignty, and compliance benefits were official product claims, and the source provided no independent security audit or proof of compliance with specific regulations.

[Source](https://workspaceupdates.googleblog.com/2026/04/gmail-end-to-end-encryption-now-available-on-mobile-devices.html)
