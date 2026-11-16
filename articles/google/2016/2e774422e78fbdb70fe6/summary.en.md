---
article_id: 2e774422e78fbdb70fe6
source_content_hash: 93f0cf8b5f443a71ae1a6e87798a3a07493ed965e122940b48fc5b3d82d220a9
source_summary_hash: d1f92bc69d29919c51d07d3e44bdc96fccfd01c2bf9a199d18596df6c4c34e46
generated_at: '2026-11-16T12:54:11+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: when Gmail detects abuse of the SMTP relay service by a domain’s user,
  we will now send admins a list of the users affected
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:11+00:00'
  input_hash: f30956873fa91208456bcc0c72aacbe9b7380a171a893b3196b3b32c8d8db4ea
---

# Updates to Gmail’s SMTP Relay Abuse Detection

The blog announced that when Gmail detected a domain user abusing the SMTP relay service, administrators would receive a list of affected users and troubleshooting steps. Administrators were advised to scan all devices used by an affected user and change the user’s password to prevent continued abuse; the post warned that spam could damage the domain’s reputation with other mail providers and affect mail flow.

## Practical use

Useful as an incident-response reference for suspected SMTP relay credential compromise or spam, including account identification, device scanning, and password rotation.

## Evidence and limitations

The post described the first notification step and did not provide detection accuracy, false-positive rates, or later protective mechanisms. The recommendations are operational response measures and do not establish that all reputation damage can be prevented.

[Source](https://workspaceupdates.googleblog.com/2016/10/updates-to-gmails-smtp-relay-abuse.html)
