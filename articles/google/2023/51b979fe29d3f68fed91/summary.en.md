---
article_id: 51b979fe29d3f68fed91
source_content_hash: 48bf7e62eff9de2755e8086fff30e8ae6f26126a666939fe792d0152542a9467
source_summary_hash: 6f612ab87154dca4162806110d9d16be2d5c10b78ce1869df0d5aadd15a68c0f
generated_at: '2026-11-16T11:43:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the group members are automatically added to a space and any changes
  to the group's membership
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:48+00:00'
  input_hash: 83a86f0597e7e3cb7e24fd4f444c18d74e00c7045457ec4a05fa8be2bdc0e0f7
---

# Add Google Groups to spaces in Google Chat

Google Chat space managers and users with permission to manage members can add Google Groups to a space. Group members are added automatically, and later additions or removals in the group are synchronized to the space. Admins can restrict this ability to group owners and managers, while member visibility continues to follow Google Groups settings.

## Practical use

Useful for managing large space memberships without adding or removing people individually, including when creating a new space.

## Evidence and limitations

Synchronization runs from Groups to Chat; membership changes in the space are not written back to the group. Some groups or members may be hidden according to Google Groups visibility settings. The blog describes a feature rolled out in stages in 2023.

[Source](https://workspaceupdates.googleblog.com/2023/09/add-google-groups-to-spaces-in-google.html)
