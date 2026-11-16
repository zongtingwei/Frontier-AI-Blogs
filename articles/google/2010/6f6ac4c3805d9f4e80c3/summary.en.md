---
article_id: 6f6ac4c3805d9f4e80c3
source_content_hash: 46517da7b0fa2813ec9aca1da0c0c4019e84cdfa17a3c3dc32b85904bd42db33
source_summary_hash: d36303899de2608b0ec0e81cdb7196b02b41483638a7d18b88f3ef7ea4d07424
generated_at: '2026-11-16T12:46:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google Apps now supports OAuth authorization on Google Apps APIs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:38+00:00'
  input_hash: 6b9796018f8273b1882c3e943aedcd3cea92f762f5c65cf11a35000056444245
---

# New OAuth Support in Google Apps APIs

The blog explains that previously Google Apps administrators had to sign API requests with username and password (ClientLogin), and that Google Apps now supports OAuth authorization on Google Apps APIs. OAuth tokens can be scoped and set to expire, making them more secure and customizable—for example, a token for the Email Migration API could not access the Provisioning API—and OAuth is an open standard. The APIs supporting OAuth at the time were Provisioning, Email Migration, Admin Settings, Calendar Resource, Email Settings and Audit APIs, available to Premier, Education Edition and Google Apps for Government in US English.

## Practical use

Administrators and developers can create scope-limited tokens for scripts under OAuth, reducing credential exposure risk and replacing the username/password ClientLogin model.

## Evidence and limitations

A September 2010 official update listing only the six APIs supported at the time; the post does not address other APIs or later expansions.

[Source](https://workspaceupdates.googleblog.com/2010/09/new-oauth-support-in-google-apps-apis.html)
