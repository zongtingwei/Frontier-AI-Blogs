---
article_id: 309b1f9dcff70548bc2d
source_content_hash: 3223603651211fbf109808ff6ce27839eae6cfb59af261b980e961a6cdb3a4ee
source_summary_hash: 583ad611f383b0de1981c94ba8d2f89885ac82383b30f08825267cbe1b816e4b
generated_at: '2026-11-16T12:44:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the launch of the interstitial prompt was temporarily rolled back for
  all domains
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:55+00:00'
  input_hash: 8b27bac2c9486ddc2aea824c7ee6812ebff43641a33e6b7d6a6d94c8defe3c7b
---

# An update on identity verification and login challenges

The blog described the login challenges feature announced in May 2014, aimed at keeping domain accounts safe from hijackers even if they have a user's username and password. During gradual rollout, many users in SSO domains unexpectedly saw prompts to enter a phone number for identity verification, causing confusion and escalations. Google temporarily rolled back the interstitial prompt for all domains until SSO domains could be fully excluded, and planned to enable login challenges for SSO domains later that year.

## Practical use

Explains why SSO-domain users saw identity verification prompts, documents the temporary rollback and plans at the time, and helps admins clarify to users and evaluate 2-Step Verification deployment.

## Evidence and limitations

This is a product release note, not a security research report; the SSO rollout timeline was only a plan at the time; the recommendation to enable 2-Step Verification is product advice.

[Source](https://workspaceupdates.googleblog.com/2014/06/an-update-on-identity-verification-and.html)
