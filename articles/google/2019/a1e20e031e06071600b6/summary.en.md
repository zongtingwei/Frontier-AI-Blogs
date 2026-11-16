---
article_id: a1e20e031e06071600b6
source_content_hash: 52f5a37c5988ab6d8e0126b4fd1488900e1108f080f4a1bdc3ff1ea7400216c2
source_summary_hash: 68caec7d193316403f881fc9acf31ce27b1267c290878a706f528aa5f20ca8b5
generated_at: '2026-11-16T12:50:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Confidential mode provides built-in information rights management controls
  in your emails by allowing senders to create expiration dates and revoke previously
  sent messages.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:47+00:00'
  input_hash: aab399e01312a0b1e5b5acc255593d60f8d81c76f291ae5153f7670e794961c7
---

# Gmail Confidential Mode enabled by default on June 25, 2019

The blog states that Gmail Confidential Mode would become generally available on June 25, 2019 and would be enabled by default for domains with Gmail enabled. Senders can set expiration dates, revoke sent messages, and require SMS verification; recipients cannot forward, copy, print, or download message content or attachments. Confidential messages replace the body and attachments with a link, and Vault can retain, preserve, search, and export them, although the body of received messages is accessible in Vault only when the sender is inside the organization.

## Practical use

Useful for emails requiring expiration controls, revocation, or additional authentication, while giving administrators domain-level enable or disable options. Vault administrators can use the description to plan retention and eDiscovery workflows for confidential messages.

## Evidence and limitations

These are historical G Suite product and administration details and do not establish that Confidential Mode prevents every form of external recording or disclosure. Vault access to the body of received confidential messages depends on whether the sender is within the organization.

[Source](https://workspaceupdates.googleblog.com/2019/05/gmail-confidential-mode-launching-on-by.html)
