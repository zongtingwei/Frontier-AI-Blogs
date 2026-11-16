---
article_id: c773371ebfdcb525bb7f
source_content_hash: 5c0098bf41d5d87e8f423ea1e886cf8470e06905ec7e5f71ab45caca7b2217db
source_summary_hash: bc15b837654acf697e0152c5a8b1ebbeafc37e96e01ccef0d5aba1b09cd49bdc
generated_at: '2026-11-16T12:42:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’ll limit the ability for less secure apps (LSAs) to access G Suite
  account data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:22+00:00'
  input_hash: 3e53369e865dfd6606ddc24b1401a58ba5fef062284f9b37c27b675d45bc8641
---

# Turning off less secure app access to G Suite accounts

Google originally planned a two-stage limit on less secure apps (LSAs) — non-Google apps accessing G Suite accounts with only a username and password: after June 15, 2020, first-time LSA connections would be blocked (covering CalDAV, CardDAV, IMAP, and Exchange ActiveSync), and after February 15, 2021, LSA access would be turned off for all G Suite accounts. Google cited hijacking risk from password-only access and recommended OAuth-based apps, with migration guidance for Outlook, Thunderbird, iOS/macOS mail and calendar, CardDAV contact sync, MDM configuration, and scanners.

## Practical use

Admins and developers can use the listed per-scenario migration steps (email, calendar, contacts, MDM, scanners) to plan deprecation of password-only apps; developers should update apps to OAuth 2.0.

## Evidence and limitations

Important: on March 30, 2020, Google announced the turn-off described here was suspended until further notice; a September 29, 2023 update pointed to a separate announcement for the latest timeline. The staged dates are the original plan, not confirmed execution dates.

[Source](https://workspaceupdates.googleblog.com/2019/12/less-secure-apps-oauth-google-username-password-incorrect.html)
