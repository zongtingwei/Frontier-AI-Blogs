---
article_id: bcc343bcf8740f6e7a5e
source_content_hash: b661df31eb3f215483e029a1ed4ee6e2f19e098f9a477cc185676e4a338c9ed2
source_summary_hash: 8489ae5a00f94ce2b996505efbeab09582b5fee3a6a9780f7c9fd13f4030ca3f
generated_at: '2026-11-16T12:55:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins the option to reduce their workload, and save time for those
  who have been locked out
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:55:55+00:00'
  input_hash: a2b80765920e3dc5d8b579c73b5c7c0156bbd2850ab974729c6520280b26e257
---

# Self-Service Password Recovery for Google Apps Users

Google Apps administrators could enable non-admin users to reset their own passwords from the Admin console under Security > Basic settings > Password Management. Users had to set up a recovery phone, and administrators were advised to review guidance on 2-Step Verification, off-boarding, and hijacked accounts before enabling the feature. It was off by default at launch and unavailable to customers using Single Sign-on (SSO).

## Practical use

This could reduce administrators’ workload for locked-account recovery and let eligible users restore access themselves.

## Evidence and limitations

The feature was disabled by default, required a recovery phone for non-admin users, and did not support SSO customers. Applicability depended on the launch-era Help Center guidance.

[Source](https://workspaceupdates.googleblog.com/2015/04/self-service-password-recovery-for.html)
