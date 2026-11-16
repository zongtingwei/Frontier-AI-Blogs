---
article_id: 934d6f7e9d5132c15a8b
source_content_hash: 843d520c730befdc38156f2a15ee5225b773378a2d7482011c8e3cd1b4f0c187
source_summary_hash: a7d89323e0475d168ecc440ebb9005f7d6cd7ad431ca3e0040630ed35b6a0570
generated_at: '2026-11-16T12:42:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'we’re making the following changes: - Additional improvements to the
  [Groups Settings API]'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:40+00:00'
  input_hash: 4a211b027f5ff99962d5112716ed166deb5fec60b1fee88c3e39b78ccb720fb8
---

# Updated Plan and Resources for Upcoming Google Groups Settings Changes

This 2019 blog post updated the plan for Google Groups settings changes based on user feedback: “Post as the group” would not be merged, “New member posts are moderated” would not be deprecated, and “Take topics” would be merged into content metadata settings. The Groups Settings API was updated on March 25, 2019 to expose to-be-merged settings plus new bits for custom roles, collaborative inbox, and group discoverability; a Google Sheet was also provided to predict a group's new settings.

## Practical use

Admins can audit existing groups via the API and use the Google Sheet to verify how merged settings will be inferred ahead of rollout on May 6 (Rapid) and June 3 (Scheduled Release domains); developers can adjust API usage accordingly.

## Evidence and limitations

This is a 2019 official announcement reflecting plans at that time; settings may have changed since. Merged-setting values are read-only (inferred) until launch.

[Source](https://workspaceupdates.googleblog.com/2019/03/an-updated-plan-resources-for-upcoming.html)
