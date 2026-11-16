---
article_id: 56c2ab79bf34e0679275
source_content_hash: d6b2b3326638dc4315a47d7c91ce3ac9116187ce2b89dc31f25e9b8245032a3b
source_summary_hash: 00d2d102fa5ebd5ad16080d07f864314ff87664eb0751db6302ea7aa93d60219
generated_at: '2026-11-16T11:52:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: set a fixed session duration for specific apps and services
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:10+00:00'
  input_hash: 2151812c6258e344b76fe2ebef883254eb34b77e922e04f3738816a6a2636872
---

# Session Length Control for Google Cloud Console and gcloud CLI Now Generally Available

The blog announced general availability of a feature first released in beta in 2019, letting Google Workspace, GCP, and Cloud Identity admins set a fixed session duration for specific apps and services. After expiration, users must re-enter credentials to access GCP Cloud Console, the gcloud command-line tool, and any other application requiring Cloud admin scopes. The feature is off by default and can be enabled at the OU level under Admin console > Security > Google Cloud session control.

## Practical use

Admins can shorten re-authentication intervals for sensitive cloud management entry points, reducing data exposure if a device is accessed without authorization.

## Evidence and limitations

The blog describes availability as of its October 18, 2021 gradual rollout; the feature is off by default and must be enabled by admins, and applies only to apps requiring Cloud admin scopes.

[Source](https://workspaceupdates.googleblog.com/2021/10/session-length-for-google-cloud-console-login-generally-available.html)
