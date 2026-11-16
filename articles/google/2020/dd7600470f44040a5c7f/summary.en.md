---
article_id: dd7600470f44040a5c7f
source_content_hash: f80378d50d611bbd245cbfe9a04c0b4dbe61d68b3373cba8c1ae31d3bf02fb0c
source_summary_hash: 5c036bf0213d1876724c9b45b989887ed7baaacf50508f1dfa96bbc7c0f4dd5f
generated_at: '2026-11-16T11:52:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google Chat will become the default chat application for your organization
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:55+00:00'
  input_hash: e6af42832a236c029194be1ee89262408b3a7fa935462fcf3bd2ed9c54769c82
---

# Migrate Users from Classic Hangouts to Google Chat via the Chat Preferred Setting

The blog describes a "Chat preferred" setting in the Admin console that lets admins migrate all users from classic Hangouts to Google Chat at once, with Chat appearing in Gmail on the web. Once enabled, all classic Hangouts apps except hangouts.google.com are disabled, users are directed to chat.google.com or the Chat mobile app, and a classic Hangouts bot notifies users of unread group messages. The setting was previously available only to a small group of customers via the Chat Accelerated Transition Program, and Google Chat must be enabled for the domain; Google recommends keeping both Chat and classic Hangouts enabled to maximize the Chat network.

## Practical use

Helps admins understand the migration entry point, the concrete changes after enabling (Chat in Gmail, which apps are disabled, migration granularity), and recommended practices. The setting was OFF by default and supported at the domain level; OU-level migration was said to come in the following weeks. Gradual rollout began June 2, 2020 for Rapid and Scheduled Release domains, up to 15 days.

## Evidence and limitations

Reflects G Suite features and rollout status as of June 2020 only; enabling Chat preferred at that time migrated all users in the domain at once. Specific steps require the linked Help Center documents.

[Source](https://workspaceupdates.googleblog.com/2020/06/migrate-your-users-from-classic-hangouts-to-chat.html)
