# Session Length Control for Google Cloud Console and gcloud CLI Now Generally Available

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-18

The blog announced general availability of a feature first released in beta in 2019, letting Google Workspace, GCP, and Cloud Identity admins set a fixed session duration for specific apps and services. After expiration, users must re-enter credentials to access GCP Cloud Console, the gcloud command-line tool, and any other application requiring Cloud admin scopes. The feature is off by default and can be enabled at the OU level under Admin console > Security > Google Cloud session control.

## Practical use

Admins can shorten re-authentication intervals for sensitive cloud management entry points, reducing data exposure if a device is accessed without authorization.

## Evidence and limitations

The blog describes availability as of its October 18, 2021 gradual rollout; the feature is off by default and must be enabled by admins, and applies only to apps requiring Cloud admin scopes.

[Source](https://workspaceupdates.googleblog.com/2021/10/session-length-for-google-cloud-console-login-generally-available.html)
