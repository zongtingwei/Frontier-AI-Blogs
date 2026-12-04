---
article_id: 9fff9d54c46d6e0273bf
source_content_hash: 29398d73ab25609a764f1d902ab71c05069669411728fa7400ca45fd3fa665c2
source_summary_hash: c7396dcc12c56872ee760e93fddd2350cc1743c266d85ce71db76b5a4425460c
generated_at: '2026-12-04T12:16:10+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Unified Claude is now generally available and on by default in current
  versions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:10+00:00'
  input_hash: 64420774553564622597f39f279f1e91078612beb0d6098beb8223e2377fd3e7
---

# Unified Claude Enabled by Default on Third-Party Clouds

The changelog announced that Unified Claude was generally available and enabled by default in current Claude Desktop versions for organizations using Amazon Bedrock, Google Cloud, or Microsoft Foundry. Users typed into one message box without first choosing chat or Claude Cowork. On devices capable of running Cowork, a message started a Cowork session following the Cowork settings; on other devices, it started a chat. Earlier chats and Cowork tasks remained in the sidebar. For administrators, an unset desktopHome value was treated as standard, enabling Unified Claude, so users whose configuration had chat enabled and Cowork disabled also received Cowork.

## Practical use

Administrators could control the experience with the Unified Claude switch in the Enterprise Admin Console or with desktopHome through MDM or a bootstrap server. Setting desktopHome to off disabled both chat and Cowork while leaving Claude Code. Organizations setting chatSessionRetentionDays were advised to set coworkSessionRetentionDays as well.

## Evidence and limitations

The default behavior applied to current Desktop versions in organizations using the listed third-party clouds. Device support determined whether a session used Cowork or chat, and existing configurations could expose users to Cowork after the change.

[Source](https://claude.com/changelog/unified-claude-desktop-on-by-default)
