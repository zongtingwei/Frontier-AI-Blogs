---
article_id: e0be3d53c1b23539f8c0
source_content_hash: 20746cfc7699cc2489587609df6512aed84f5988afff0de6d972c27370c80710
source_summary_hash: c7dd69f3eeca67836b7162e5d9f3a80c51f49b9236cbf965e782509874ddf9dc
generated_at: '2026-11-16T13:01:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: AuthSub is an authentication proxy service bundled with the Google
  Data APIs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:15+00:00'
  input_hash: bb106357d85dae234e3eb602d72a441718fbd14c03b8a096cc909f3186d8eab8
---

# AuthSub Enabled for Google Apps Accounts

AuthSub was an authentication proxy service bundled with the Google Data APIs. It allowed users to give third-party applications secure access to Google Apps service data without giving those applications their usernames and passwords; developers were directed to the AuthSub documentation for enabling it in web applications.

## Practical use

It was intended for web applications that needed Google Apps data access without directly collecting users’ passwords.

## Evidence and limitations

The blog does not specify authorization scopes, token lifetimes, revocation procedures, or detailed security configuration; it only describes the AuthSub integration available at that time.

[Source](https://workspaceupdates.googleblog.com/2008/04/authsub-enabled-for-google-apps.html)
