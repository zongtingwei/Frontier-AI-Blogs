# Migrate Users from Classic Hangouts to Google Chat via the Chat Preferred Setting

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-02

The blog describes a "Chat preferred" setting in the Admin console that lets admins migrate all users from classic Hangouts to Google Chat at once, with Chat appearing in Gmail on the web. Once enabled, all classic Hangouts apps except hangouts.google.com are disabled, users are directed to chat.google.com or the Chat mobile app, and a classic Hangouts bot notifies users of unread group messages. The setting was previously available only to a small group of customers via the Chat Accelerated Transition Program, and Google Chat must be enabled for the domain; Google recommends keeping both Chat and classic Hangouts enabled to maximize the Chat network.

## Practical use

Helps admins understand the migration entry point, the concrete changes after enabling (Chat in Gmail, which apps are disabled, migration granularity), and recommended practices. The setting was OFF by default and supported at the domain level; OU-level migration was said to come in the following weeks. Gradual rollout began June 2, 2020 for Rapid and Scheduled Release domains, up to 15 days.

## Evidence and limitations

Reflects G Suite features and rollout status as of June 2020 only; enabling Chat preferred at that time migrated all users in the domain at once. Specific steps require the linked Help Center documents.

[Source](https://workspaceupdates.googleblog.com/2020/06/migrate-your-users-from-classic-hangouts-to-chat.html)
