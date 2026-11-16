---
article_id: f2d40a2c25610c121fd1
source_content_hash: 489f45f6814956b58103f397316417ff9d417721bf33248cc08e064b6bad0a08
source_summary_hash: 7b2a67d853935a151f1cd9318d3a0342a08e9cfaa1eb736ceb23f8c1ddad6772
generated_at: '2026-11-16T11:38:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: direct messages with external participants will respect the retention
  policy of the user who created the conversation.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:49+00:00'
  input_hash: 7f48d37d1a83dc95fcf00bd9635b81ff8cc2d49436e24294e79a23c58ebefcc1
---

# Google Chat changes retention and automatic deletion rules for one-to-one direct messages

The blog announced that external one-to-one direct messages in the Chat interface would follow the conversation creator’s retention policy, while this change would not affect Vault or Data Export access for users with a Vault policy applied. For conflicting policies within the same organization, the longer retention period would apply, with custom rules taking precedence over default rules; automatic deletion would affect both users’ interfaces and use the shorter period when both had a policy, while Vault would continue retaining messages under its retention rules. The changes were scheduled to apply to new conversations from May 1, 2025, with existing conversations migrating from June 2 and completion expected by August 1.

## Practical use

Supports checks of external chat settings, Vault policies, and export plans: the announcement planned additional preservation of affected direct messages until February 1, 2026, for organizational downloads, and recommended using is:externalmanaged after August 1, 2025, to narrow exports to externally managed conversations.

## Evidence and limitations

Users without Vault or an applied Vault policy could lose access to some conversations in the Chat interface and Data Export. Migration completion was an estimate at the time, and additional preservation was temporary; neither establishes present-day data availability.

[Source](https://workspaceupdates.googleblog.com/2025/03/changes-to-retention-policy-for-direct-messages-with-external-participants.html)
