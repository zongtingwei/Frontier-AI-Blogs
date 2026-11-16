---
article_id: 54206901aa7d503bb951
source_content_hash: 79db5246eac1d41aeac72b202bc10170c7562e4269ba3740dcbe10432a545877
source_summary_hash: 63e0c357b8c8d52489a7fd6d78bc0183d66c9f50c163aa4bf36498d4db85a017
generated_at: '2026-11-16T12:42:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 2-Step Verification, an extra verification step that automatically
  requests verification when certain conditions are met
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:25+00:00'
  input_hash: 224d6eab4a2cde726ca6bd3de8a1ab6819f4f307b8f0d21e8f8c19eaff5003ad
---

# Use Google 2-Step Verification and risk-based login challenges with 3rd-party identity providers

The blog announced that organizations using 3rd-party identity providers (SSO) could enable two Google security features at the time: 2-Step Verification, which automatically requests extra verification under certain conditions (such as a new device or browser), and risk-based login challenges, which analyze user access patterns and present additional challenges when behavior looks suspicious. Admins configure this in Admin console > Security > Login challenges > Post-SSO verification, can enforce it for specific users only, and can apply it at no additional cost for users predominantly accessing Google resources. The feature rolled out gradually starting September 26, 2019, off by default and enableable at the OU level, for all G Suite and Cloud Identity editions.

## Practical use

Lets admins strengthen account protection alongside third-party SSO and selectively enforce Google 2-Step Verification for users accessing sensitive information, without extra cost.

## Evidence and limitations

Off by default and must be enabled by admins at the OU level; users complete Google verification after signing in to the third-party IdP. Content reflects the feature state at its 2019 release.

[Source](https://workspaceupdates.googleblog.com/2019/09/use-google-2-step-verification-with-3rd-party-identity.html)
