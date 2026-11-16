---
article_id: b1788b6d658c6ba4364f
source_content_hash: ecdb9d9299cb82462f75405a50cc9db9798393f8750b92fe27b18b035ad3938b
source_summary_hash: 2da111bef0dedb6ea48ebbf4f14ebf4ae6bc8cf87b06b155ef127fbbb82caeb9
generated_at: '2026-11-16T11:46:59+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: If a risky session is detected, we will issue extra challenges such
  as mobile notifications or the use of a security key
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:59+00:00'
  input_hash: 0fbe53072e6f00a48b5deca69cc55ee1c32606c7d0af8e638e80a1d4d7a6b7c0
---

# Risk-Based Reauthentication Strengthens Admin Console Protection

The blog extended Admin console protection beyond its existing hourly reauthentication by adding signals that detect possible cookie-theft sessions. When a risky session is detected, the system may require extra challenges such as a mobile notification or security key; after successful verification, the user returns to the original admin page, and the challenge attempts are recorded as Admin log events.

## Practical use

This adds session-hijacking protection for administrators and creates logs that can support later investigation.

## Evidence and limitations

At the time, the protection was enabled by default for all Google Workspace and legacy G Suite Basic and Business customers. The blog provided no quantitative measurements of false positives, interception rates, or security effectiveness. Administrators could temporarily disable login challenges, but the blog recommended doing so only after credibly confirming the user's identity.

[Source](https://workspaceupdates.googleblog.com/2022/10/stronger-admin-console-protection.html)
