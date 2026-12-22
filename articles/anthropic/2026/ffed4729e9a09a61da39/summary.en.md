---
article_id: ffed4729e9a09a61da39
source_content_hash: a2a7acd936b8eb3a6e3deb4654245e4a69e4ead53363d7deb66f7a3d1d1476bf
source_summary_hash: 94a97d2f1dc2518e1482891cb4c6f90e3071ff4a7c5cd3e1357849f36be7c2ac
generated_at: '2026-12-22T05:58:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: read nearly the same enrollment records that people with analytics
  access
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:47+00:00'
  input_hash: c8eb1dc9e0e6b6f3e517479a62e19b00f2d60ced477526a0f7a4793a10672417
---

# Admin API now returns Claude Academy enrollments

The blog announces a new read-only Admin API endpoint, GET /v1/organizations/academy/enrollments, letting organizations' own software read nearly the same enrollment records as the Claude Academy Org report page. Organization primary owners must create an Admin API key with the read:academy permission; the key does not expire and is not tied to an individual. Each record shows a last-changed timestamp, reflecting when learners started or exited courses.

## Practical use

Enterprise admins can integrate Academy enrollment data into their own systems for automated reading and syncing without manual logins.

## Evidence and limitations

The feature was generally available for Enterprise plans at the time and is read-only; availability for other plans was not stated in the blog.

[Source](https://claude.com/changelog/academy-enrollments-in-the-admin-api)
