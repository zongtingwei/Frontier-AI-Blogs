# Use Google 2-Step Verification and risk-based login challenges with 3rd-party identity providers

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-26

The blog announced that organizations using 3rd-party identity providers (SSO) could enable two Google security features at the time: 2-Step Verification, which automatically requests extra verification under certain conditions (such as a new device or browser), and risk-based login challenges, which analyze user access patterns and present additional challenges when behavior looks suspicious. Admins configure this in Admin console > Security > Login challenges > Post-SSO verification, can enforce it for specific users only, and can apply it at no additional cost for users predominantly accessing Google resources. The feature rolled out gradually starting September 26, 2019, off by default and enableable at the OU level, for all G Suite and Cloud Identity editions.

## Practical use

Lets admins strengthen account protection alongside third-party SSO and selectively enforce Google 2-Step Verification for users accessing sensitive information, without extra cost.

## Evidence and limitations

Off by default and must be enabled by admins at the OU level; users complete Google verification after signing in to the third-party IdP. Content reflects the feature state at its 2019 release.

[Source](https://workspaceupdates.googleblog.com/2019/09/use-google-2-step-verification-with-3rd-party-identity.html)
