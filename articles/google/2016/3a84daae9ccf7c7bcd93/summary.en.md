---
article_id: 3a84daae9ccf7c7bcd93
source_content_hash: f21bd27b07176321a1bf10917869de792322d9302e2714991ba8ac920b6049c1
source_summary_hash: 0d4790e38c46c809af05dd43c7e6d5946c147602db3ca3fe8007d4bd153ca2e8
generated_at: '2026-11-16T12:44:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: scheduled to take effect on October 5, 2016
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:07+00:00'
  input_hash: 71fffaae6822f243de4f9e20ebbe39531e9650f11f1ae05191adc5e07ea8f10c
---

# Update: Increased Account Security via OAuth 2.0 Token Revocation

The blog updated a previously announced and then deferred security policy: OAuth 2.0 tokens would be revoked when a user's password was changed, initially limited to mail scopes only, excluding Apps Script tokens, with Google Apps Marketplace apps also not subject to revocation. The change was scheduled to take effect October 5, 2016; afterward, third-party mail apps like Apple Mail and Thunderbird, multi-scope apps including a mail scope, and mobile mail apps would stop syncing after a password reset until re-authorized. Google noted password changes alone should not be relied on for account security.

## Practical use

Admins can prepare by notifying users of third-party mail apps that re-authorization is needed after password resets, and use the official account-security checklist for suspected compromises.

## Evidence and limitations

Initially limited to mail scopes; behavior for third-party mobile mail apps aligned with existing Gmail iOS/Android app requirements; additional scopes would be communicated in advance; not a complete account-security solution.

[Source](https://workspaceupdates.googleblog.com/2016/09/update-increased-account-security-via.html)
