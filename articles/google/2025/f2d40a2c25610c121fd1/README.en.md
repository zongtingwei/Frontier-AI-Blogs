# Google Chat changes retention and automatic deletion rules for one-to-one direct messages

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-17

The blog announced that external one-to-one direct messages in the Chat interface would follow the conversation creator’s retention policy, while this change would not affect Vault or Data Export access for users with a Vault policy applied. For conflicting policies within the same organization, the longer retention period would apply, with custom rules taking precedence over default rules; automatic deletion would affect both users’ interfaces and use the shorter period when both had a policy, while Vault would continue retaining messages under its retention rules. The changes were scheduled to apply to new conversations from May 1, 2025, with existing conversations migrating from June 2 and completion expected by August 1.

## Practical use

Supports checks of external chat settings, Vault policies, and export plans: the announcement planned additional preservation of affected direct messages until February 1, 2026, for organizational downloads, and recommended using is:externalmanaged after August 1, 2025, to narrow exports to externally managed conversations.

## Evidence and limitations

Users without Vault or an applied Vault policy could lose access to some conversations in the Chat interface and Data Export. Migration completion was an estimate at the time, and additional preservation was temporary; neither establishes present-day data availability.

[Source](https://workspaceupdates.googleblog.com/2025/03/changes-to-retention-policy-for-direct-messages-with-external-participants.html)
