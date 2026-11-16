---
article_id: e2c9e9b61d02cecc4873
source_content_hash: e17a5084d19c15278a4974aaf2078a99e2d21dfd679c5f36e688407b116d86b8
source_summary_hash: 0c988efd9e006bb58cca49339c10e59c10c34a0c7ef7e504d88297a33fb0c05c
generated_at: '2026-11-16T11:53:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Access to LSAs will be turned off for all Google Workspace accounts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:08+00:00'
  input_hash: 5f93f980032d6fb60addcd66370c4f7ec9aa0b8eb27659b5e4540fc1d0c64161
---

# Google Workspace timeline for winding down Less Secure Apps and Google Sync

The blog announces that Google Workspace will end support for third-party apps signing in with only a username and password (Less Secure Apps, LSA) and will sunset Google Sync, requiring OAuth instead. Per the official report: LSA access is turned off in two stages—LSA settings are removed from the Admin console starting June 15, 2024, with enabled users able to continue until September 30, 2024, after which password-only CalDAV, CardDAV, IMAP, and POP access is disabled for all accounts. Google Sync blocks new users starting June 15, 2024, and existing users starting September 30, 2024. Later updates show the rollout was paused multiple times, and the April 29, 2025 update states LSA support ends May 1, 2025.

## Practical use

Admins can use this to plan migration of users and devices (scanners, mail clients, calendar/contacts apps) to OAuth or app passwords before sign-in breaks.

## Evidence and limitations

Dates must be distinguished: the final LSA disablement was postponed several times, set to May 1, 2025 by the April 29, 2025 update, and applies only to LSA; existing Google Sync users still lose access September 30, 2024. Personal accounts only lose the IMAP toggle—IMAP stays enabled over OAuth with no action required.

[Source](https://workspaceupdates.googleblog.com/2023/09/winding-down-google-sync-and-less-secure-apps-support.html)
