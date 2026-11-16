---
article_id: 3d8a8e77bafef9f80905
source_content_hash: 4fb7b48f03d26f68420990c5accb0aa6e5de72e86902befb8e8b104a1d0efe3b
source_summary_hash: 638e49154fe2efaf87b40fe44fa3d590d9dba3a85e13675cd43a1f5690b40b27
generated_at: '2026-11-16T12:45:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: set up custom alerts for any of the following audit stream types
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:03+00:00'
  input_hash: aa9591ffb0116b7d0d9416ff5d99aadb035302be041cf141e8e81386f1d56fc9
---

# Custom alerts on audit events for Google Apps admins

The blog describes a feature launched at the time letting Google Apps admins set custom alerts on the admin, token, calendar, login, and Drive audit streams (Drive audit for Drive for Work and Education customers only). Admins could name and define the triggering audit event, add granular criteria such as the username performing the activity (e.g., alert when a specific user deletes a calendar), and specify alert recipients, with setup via the 'Set Alert' button on audit pages and management via the 'Manage alerts' page. Drive alerts covered sensitive events like making a document public or changes in sharing permissions.

## Practical use

Helps administrators configure security alerts for specific audit events and criteria, aiding detection of suspicious logins or administrative setting changes.

## Evidence and limitations

Drive audit alerts were limited to Drive for Work and Google Apps for Education customers; this reflects the 2015 feature set, not the current product.

[Source](https://workspaceupdates.googleblog.com/2015/04/set-custom-alerts-on-audit-events-for.html)
