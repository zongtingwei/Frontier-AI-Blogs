---
article_id: 9aeacf049de6a5cee659
source_content_hash: eb5527baf4612c0a7b5a37233a7206836a59b2f8536b134328889676f7763b05
source_summary_hash: d6052f2d086c0914e07ceaedbae0d94d65ab632a8d30f6e7d3ea1c9dcf78fc49
generated_at: '2026-11-16T11:53:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: users can log in to macOS devices with their Google Workspace or Cloud
  Identity login credentials
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:08+00:00'
  input_hash: 76bdb6db702e47e7819a8f8add936d1b719bbaa19fd06491f1833ff08f29f87d
---

# Use Secure LDAP to Log into macOS with Google Credentials

The blog announces that starting December 2020, Secure LDAP can be used on macOS devices, letting users log in with their Google Workspace or Cloud Identity credentials. Google stated this simplifies access management via a single directory (the Workspace IAM platform), centralizes identity and access policies, and reduces dependence on legacy identity infrastructure.

## Practical use

Helps admins understand the macOS client configuration path and eligible subscription editions as of that time, for designing identity management setups.

## Evidence and limitations

Limited to Business Plus, Enterprise Standard/Plus, G Suite Education, Enterprise for Education, and Cloud Identity premium editions; requires admin enablement with no end-user action. Current availability should be checked against official documentation.

[Source](https://workspaceupdates.googleblog.com/2020/12/secure-ldap-mac-os-google-login.html)
