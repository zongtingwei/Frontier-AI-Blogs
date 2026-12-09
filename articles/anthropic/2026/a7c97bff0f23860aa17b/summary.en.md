---
article_id: a7c97bff0f23860aa17b
source_content_hash: 76385aabd9e5a42e112c47e838d8042b867caf285c3c0c873dbf7e358fb60b6c
source_summary_hash: 9b6ca811238c491b312c8acbe1b29573ffe789abc7b7ecc2865f8e382821545e
generated_at: '2026-12-09T00:34:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Admins can now give Claude Tag read-only access to a GitHub repository
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:34:45+00:00'
  input_hash: 7b57d5ccdd8dc3c4edb530bbe6054bbe9c920bf264559f362d0dcec07748cd62
---

# Claude Tag now supports read-only GitHub access

The blog describes how administrators can configure read-only access to a GitHub repository for Claude Tag via Organization settings > Claude Tag > Claude's access. Members in channels like support or sales can ask Claude how code works, but unless otherwise authorized, Claude cannot push changes or open pull requests. The feature was available for Team and Enterprise plans at the time.

## Practical use

Helps admins understand how to open repository Q&A to team members in a read-only manner, reducing the risk of accidental code changes; useful as a reference before configuring permissions.

## Evidence and limitations

The information is based on the official changelog; feature availability (Team and Enterprise plans) and the settings path depend on documentation at that time. Read-only access still must be manually configured by an admin in organization settings.

[Source](https://claude.com/changelog/claude-tag-read-only-github-access)
