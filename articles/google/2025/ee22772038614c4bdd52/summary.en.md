---
article_id: ee22772038614c4bdd52
source_content_hash: 34ad16d4e9aa4c18ebe3ccf95817f9a2a646f822ff4d8e52993f5c8556c1668f
source_summary_hash: 81455ae2881ab7c20ab92895590f72df84f3d0b865ab2a828e499b4363e84fcf
generated_at: '2026-11-16T11:35:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: now users can configure their own keys in Gmail, without needing an
  admin.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:43+00:00'
  input_hash: bfc3c8f724fdcb71aa420039a25e75b0528c531ba25752bc4b9226d59f9c740f
---

# Gmail lets users manage hardware key certificates for client-side encryption

The blog introduced hardware key certificate management in Gmail, allowing users with hardware keys such as PIV/CAC smartcards to manage digital signature and encryption certificates directly in settings rather than having administrators upload encryption keys for them. Administrators must first enable and install the Workspace Hardware Keys application on users’ devices; the official explanation states that client-side encryption makes email bodies and attachments indecipherable to Google servers, with customers controlling the keys and the identity service used to access them.

## Practical use

Useful for adjusting hardware key deployment and certificate configuration workflows so users can maintain their own certificates after device preparation, reducing administrator handling.

## Evidence and limitations

At the time, availability was limited to Google Workspace Enterprise Plus customers with Assured Controls and Assured Controls Plus. User configuration still depended on prior application deployment by administrators, and the article provided no independent security testing results.

[Source](https://workspaceupdates.googleblog.com/2025/06/hardware-key-certificate-management-for-client-side-encryption-in-gmail.html)
