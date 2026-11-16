---
article_id: b77edeb57b3672bb1d92
source_content_hash: fb17929c9ddd31032f6f4ba4d407bd253b971b2e82169be260bbd245f7bf28b9
source_summary_hash: 606174b328cd884b889f1076f126d85f761ca0407a65aeea00bbd03851fd2a4b
generated_at: '2026-11-16T11:36:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: email systems using 3DES for SMTP connections will be unable to deliver
  emails to Gmail accounts.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:55+00:00'
  input_hash: fa22e7f3d5c4d6a646379c595939333e14279ddac9267cc1f3bfdf7dbcec6b5c
---

# Gmail Announces End of 3DES Support for Incoming SMTP Connections

The blog announced that Gmail would stop supporting 3DES for incoming SMTP connections from May 30, 2025, stating that email systems still using the cipher would subsequently be unable to deliver messages to Gmail accounts, to reduce risks associated with outdated encryption. Google instructed administrators to check all sending systems and use supported, more modern TLS ciphers; domains that had recently sent mail to Gmail over 3DES would receive notifications, and users receiving affected messages would also see warnings.

## Practical use

Provides a reference for checking email infrastructure migrations, identifying sending systems still using 3DES, and finding traffic inspection guidance and supported ciphers through the source's Help Center links.

## Evidence and limitations

The announcement applied to all Workspace customers and concerned 3DES support for incoming Gmail SMTP connections. The text did not list replacement ciphers or provide results from actual migration or delivery tests.

[Source](https://workspaceupdates.googleblog.com/2025/05/update-for-gmail-support-for-the-3des-encryption-cipher-for-incoming-smtp-connections.html)
