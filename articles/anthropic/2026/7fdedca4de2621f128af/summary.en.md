---
article_id: 7fdedca4de2621f128af
source_content_hash: eb544cabbfef2e9de153e85c1502fedc492dd486fe16685ded45755f0af0e84b
source_summary_hash: 0605f7553ac427186a60fdf949c59c98ad1e1274173785ff863da76881def2de
generated_at: '2026-12-04T12:17:31+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: IT can now onboard and offboard people from its own systems
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:31+00:00'
  input_hash: 28717e9e152973c3bd7a14a9dd1ed71152454d5d38ba341f6957224c9078df45
---

# Manage Claude Enterprise Members with the Admin API

The blog introduced a beta Admin API for every Claude Enterprise organization, allowing IT to onboard and offboard people from its own systems. It supported listing members, finding one by email, changing roles, removing members, sending and withdrawing invitations, managing groups and memberships, and reading custom roles.

## Practical use

It enables organizations to connect Claude Enterprise member, invitation, and group administration to existing identity-management or automation workflows.

## Evidence and limitations

The API was in beta and limited to Enterprise organizations, and custom roles were read-only. Group and custom-role requests required the anthropic-beta: ce-user-management-2026-07-13 header, while member and invitation requests required no beta header.

[Source](https://claude.com/changelog/admin-api-enterprise-user-management)
