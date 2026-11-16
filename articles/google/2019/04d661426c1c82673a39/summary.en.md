---
article_id: 04d661426c1c82673a39
source_content_hash: 43a128338f7833440430b64918be1ba75c9d610aad1bf16735ff1a12efae36b4
source_summary_hash: 3d92e8255599beb45c134a9f5563a4e3e6c3e3b5e8742c5e5c7bdcd1595cd040
generated_at: '2026-11-16T12:43:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: creating expiration dates or revoking previously sent messages, and
  removing options for recipients to forward, copy, print, and download
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:04+00:00'
  input_hash: 36183293f191ee1824b9cae595a7ab6647c29b76b53475d57f9a82de018876d9
---

# Keep Data Secure with Gmail Confidential Mode (Beta)

Google opened a beta program for Gmail confidential mode to all G Suite customers. The feature lets users set expiration dates or revoke access to sent messages, uses built-in Information Rights Management (IRM) to remove forward, copy, print, and download options, and can require recipients to authenticate via SMS passcode. Admins must enable it in the Admin console; it is OFF by default.

## Practical use

Organizations and users can set expiration dates, SMS passcodes, and early revocation on sensitive emails, reducing the risk of confidential information being accidentally shared with the wrong people.

## Evidence and limitations

The blog explicitly states confidential mode does not prevent recipients from taking screenshots or photos, and malicious programs on recipient devices may still copy or download content. Vault retains and can search confidential mode messages, but the body of received messages is accessible in Vault only if the sender is from within your organization.

[Source](https://workspaceupdates.googleblog.com/2019/03/keep-data-secure-with-gmail-confidential-mode-beta.html)
