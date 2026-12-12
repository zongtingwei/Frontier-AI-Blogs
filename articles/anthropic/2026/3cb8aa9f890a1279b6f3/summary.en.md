---
article_id: 3cb8aa9f890a1279b6f3
source_content_hash: e821f00b1c92c771d14a7f6c086f30267875fdad10244c114fdb7f27acd147fa
source_summary_hash: e272971f13ed32a9435adf73e7cb452227dc7e7895d4019e043d66ee0ba5fd13
generated_at: '2026-12-12T02:42:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: idle chat, Cowork, and Code sessions permanently deleted from people's
  devices
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:34+00:00'
  input_hash: 83ead63d00c7ed64e300b03d87efc7c76bd80ce5a1d92b2a691d94a6bd23b2be
---

# Auto-delete idle sessions in Claude Desktop third-party (3P) deployments

Claude Desktop third-party (3P) deployments add a session retention feature: admins can set chatSessionRetentionDays, coworkSessionRetentionDays, or codeSessionRetentionDays so that idle chat, Cowork, and Code sessions are permanently deleted from users' devices, along with related files, after a specified number of days. Session types without a setting do not enable auto-deletion.

## Practical use

Admins can use this to configure local session data retention for third-party Claude Desktop deployments, reducing leftover session records and files on devices for data cleanup or compliance needs.

## Evidence and limitations

The feature applies only to third-party deployments where organizations configure their own inference provider, and does not cover other ways of using Claude Desktop; specific behavior details require consulting the official documentation.

[Source](https://claude.com/changelog/desktop-3p-session-retention)
