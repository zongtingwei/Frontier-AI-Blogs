---
article_id: bf450a65ef1605bbab8a
source_content_hash: c66ce4ef603511ab5ea3e66a7d7b44b47ab91d4e2915eb79a8db5f0d84dbe049
source_summary_hash: efd0ed33496da83c9bbc36f11b4ca701c8f7c9a56a4ff57f6f59d9ebaff0fe60
generated_at: '2026-11-13T10:45:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Anything Claude posts is visible to everyone in the channel.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 649c9a3bfd8de4da9b811f050f3256944ab31ab67d62b981fc9695fd1e8a6bb3
---

# Claude Tag now supports personal connectors in channels

The article introduces personal connector support in the Claude Tag beta, letting users in Slack channels request access to their own calendars, files, or business systems, complementing channel-shared connectors. Users can review each reply before posting, or run in automatic mode where Claude screens sensitive content; personal actions are logged to the personal account while channel actions remain under the service account. The feature was rolling out to Team, with Enterprise to follow.

## Practical use

Useful for teams planning channel agent permissions, helping distinguish personal requests, shared service accounts, pre-publication review, and unattended-task permission boundaries.

## Evidence and limitations

Personal connectors do not support unattended execution; scheduled or proactive tasks still rely on admin-configured channel connectors. Anything Claude posts is visible to all channel members, and automatic sensitive-content screening is not a confidentiality guarantee.

[Source](https://claude.com/resources/articles/claude-tag-now-supports-personal-connectors-in-channels)
