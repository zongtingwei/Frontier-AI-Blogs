---
article_id: dadbb1a00bed63fd0e9d
source_content_hash: d366fa1891f9910baf436b97560d93da1ea91e2e1f7a5ec60d44df6c5a8b09b1
source_summary_hash: 27a1d4342df4021e51fcf918f2629d7f95a3b5a339299736ff983195175b847b
generated_at: '2026-11-16T11:33:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This change ensures that owners always have direct access to manage
  the settings, sharing permissions, and lifecycle
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:34+00:00'
  input_hash: 2f49b0a2fe76aadac61be036adbda9ec0fa21d39f78d508424d7191a18922025
---

# Google Calendar automatically lists all owned secondary calendars

The blog described a change that would keep all owned secondary calendars visible in Google Calendar's settings list for managing settings, sharing permissions, and lifecycle, with an option to show them in the main view. Owners wishing to stop managing a calendar could transfer ownership and then unsubscribe, or permanently delete it for all subscribers; Google recommended owning no more than 100 calendars per user, with calendars added gradually for accounts exceeding that level, and extended rollouts starting January 19, 2026, for personal accounts and January 27 for Workspace, potentially taking longer than 15 days.

## Practical use

Useful for locating owned calendars previously missing from the settings list, reviewing ownership, and preserving team access by transferring ownership.

## Evidence and limitations

The 100-calendar figure is Google's recommendation for stability; owned calendars might not sync automatically with Apple Calendar and may require manual selection and synchronization enablement. The update applies by default and requires no administrator action.

[Source](https://workspaceupdates.googleblog.com/2026/01/automatic-addition-owned-secondary-calendars.html)
