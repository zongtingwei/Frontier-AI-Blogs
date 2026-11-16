---
article_id: 9f6f8ba62c5494e19469
source_content_hash: f66a006a4c2fad694af02b92b938d74840753f879aabef9c4afc466643e3ace0
source_summary_hash: d417b62b26a15189bafe0aaf6c107ac729763578e02f1b7a462c8ce869e9bfc6
generated_at: '2026-11-16T12:54:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: super admins who enable “Super admin account recovery”
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:02+00:00'
  input_hash: 5783cf29dc65e9b35ec398c964a563cddb5997cbf69b6552134b4b0249f8e931
---

# Password recovery for super admins and a new interface for security settings

The blog introduces a "Super admin account recovery" setting in G Suite: once enabled, super admins who have added recovery options can recover their own accounts via the "Forgot password?" link on the sign-in page, without contacting another super admin or Google Support. Basic security settings in the Admin console are also gradually migrating to a streamlined card-based interface, with most changes not affecting configuration.

## Practical use

Addresses the pain point of locked-out super admins who previously depended on other admins or support, speeding up account recovery; admins can enable the recovery setting at the domain, OU, or group level.

## Evidence and limitations

The setting is OFF by default for most current and all new customers; existing customers with fewer than three super admins or 500 users have it ON by default to match previous behavior; interface migration is gradual, and workflow-affecting changes will be announced. The information reflects the status described in the January 2020 official blog.

[Source](https://workspaceupdates.googleblog.com/2020/01/password-recovery-for-gsuite-super-admins.html)
