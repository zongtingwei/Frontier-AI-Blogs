---
article_id: 808c23f9f18916830427
source_content_hash: 4c84c7a2e54800bb3756d9c7c618e64032c552fc0677b02449a7bd5cc610b46a
source_summary_hash: b53e353429155ebea77c18afb4129b28511421fbfbfecab6869f7bfb93679f0b
generated_at: '2026-11-16T12:42:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: hide all attribution for shared mailboxes in your domain
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:07+00:00'
  input_hash: 223ecd15781792a10c25b5c3153e7e7597701f8aa688794eade7737f308c8689
---

# New controls for displaying sender attribution for shared mailboxes

Google added new controls for “Sender Attribution for Shared Mailboxes” in Gmail: end users can specify what information is included in the email header of messages sent by delegates, while admins can hide all attribution for shared mailboxes at the domain or OU level via the Admin console (Apps > G Suite > Gmail > User settings > Mail Delegation); the admin setting overrides and disables the user setting. Attribution remains on by default.

## Practical use

Organizations can customize attribution at the domain, OU, or user level — e.g., clarifying who drafted an email sent by an executive admin on behalf of a CEO, or presenting uniform responses from a customer-facing info@ mailbox.

## Evidence and limitations

If an admin hides attribution at the domain or OU level, end users can take no action; the default admin setting is “Allow users to customize this setting” and “Show the account owner and delegate who sent the email.” Gradual rollout (up to 15 days) for both release types starting January 7, 2020.

[Source](https://workspaceupdates.googleblog.com/2020/01/sender-attribution-controls-gmail.html)
