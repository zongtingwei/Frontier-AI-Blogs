---
article_id: f693bc778d3046a304c2
source_content_hash: 6d598e1a35680d9aaabc2453c576928a0b68c1c5cae0e50b20c7c42d17d44907
source_summary_hash: cadbea65ff54f646a11a65f023412730a9865da75bb3f5f1f25a59cb53a84232
generated_at: '2026-11-16T12:47:06+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Now, we’re enhancing session length controls by allowing you to exempt
  specific applications from the reauth policy
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:47:06+00:00'
  input_hash: 05884e4c72a42884d04421e504d0305f3869645df0af8c9a6b09432ea9fa9aad
---

# Make Specific Applications Exempt from Session Length Policy

Google Cloud session controls added a trusted-app exemption mechanism. Cloud Identity administrators can place specific applications on a trusted list when they do not handle reauthentication properly or use user credentials for server-to-server tasks, while session-length controls remain enabled for other GCP administrative surfaces. The feature was off by default and had to be enabled manually.

## Practical use

Useful for deploying reauthentication controls gradually while avoiding crashes or service failures in applications that cannot handle session expiration.

## Evidence and limitations

Exempted applications do not receive the session-length constraint, which can reduce the coverage of a uniform reauthentication policy. The source gives no specific session durations or application compatibility test results.

[Source](https://workspaceupdates.googleblog.com/2020/11/session-length-cloud-console-update-exempt-apps.html)
