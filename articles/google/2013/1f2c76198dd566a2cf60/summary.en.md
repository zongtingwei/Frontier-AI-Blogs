---
article_id: 1f2c76198dd566a2cf60
source_content_hash: fa0be3a9241d19877b87fa942c6a36c61957e83eeb443d4ede787af01adaffcf
source_summary_hash: 4e9e28d51939f5b3457c9de44e77b6ed38b3c1908a99f61936f33b321c4a5ed1
generated_at: '2026-11-16T12:57:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Starting this week the existing Admin console URL
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:22+00:00'
  input_hash: 5a8ce9d6244570403774370a128213071904522f0aab3be03f0d21cfe62b9923
---

# New URL for the Admin console

The blog announced that the existing Admin console URL would redirect to a login URL at accounts.google.com. For SSO-enabled domains without a defined network mask, only Super Admins could sign in with a Google password, while non-Super Admins would be redirected to the configured SSO login page.

## Practical use

Administrators could use this information to update bookmarks, login instructions, and SSO procedures.

## Evidence and limitations

The change applied to Google Apps for Business, Education, and Government. It describes the transition at that time and does not state later URL or login policies.

[Source](https://workspaceupdates.googleblog.com/2013/06/new-url-for-admin-console.html)
