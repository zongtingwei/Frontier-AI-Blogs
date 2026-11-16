---
article_id: 0acf9ffe743407721d45
source_content_hash: 507a424ceeb2a483c2b22479059036e13992dc1b98804153987285b7d3a95be5
source_summary_hash: 8e7c4506426ad343953fb7b739b89f4963216154fd0e7e9f759797b685250e6e
generated_at: '2026-11-16T11:09:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: assign administrator roles to users, groups, or service accounts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:06+00:00'
  input_hash: 2b1b5a7c294b8285a698da8bd49d8dd2155229bed39b7ac482f693cc19e1d3be
---

# Google Admin console adds temporary administrator role assignment

The blog announced that admins can now assign administrator roles to users, groups, or service accounts for a defined period of time, with access automatically revoked once expiration is reached. Super admins can choose predefined durations (such as 30 days) or set a custom expiration date and time. Temporary roles cannot be assigned to the primary admin, who requires permanent super admin privileges.

## Practical use

Helps minimize security risks by reducing standing privileges, and removes the manual overhead of tracking and revoking temporary privileges for short-term projects, absence coverage, or external audits.

## Evidence and limitations

Feature is admin-facing with no end-user setting; available to all Google Workspace customers on Rapid and Scheduled Release domains now.

[Source](https://workspaceupdates.googleblog.com/2026/09/assign-temporary-administrator-roles-in-the-Google-Admin-console.html)
