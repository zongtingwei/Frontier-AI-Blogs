---
article_id: 7dd5fbf8b093aa516c95
source_content_hash: 1fb8dd4fd21b3d788c8d27495aef74b52dc80c4062fca2fad25dc9982d577937
source_summary_hash: 5bdf13eb5421620d9ad65b06bc54201c0ecbb6126c6557bb6f9ae134a4a20b1b
generated_at: '2026-11-16T12:43:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’ve decided to push the start of that rollout back to April 10, 2017
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:54+00:00'
  input_hash: 2feb7bce44c372e7d00bd3b44e8caec19d0646118e51f8abb8c16d7faf6bef97
---

# Google Accounts Login Page Refresh Update: Rollout Pushed to April 10, 2017, with G Suite Impact Details

The blog announces that the new Google Accounts login page, originally set to roll out on April 5, 2017, is delayed to April 10, with a consistent design across computers, phones, and tablets. For customers not using third-party SSO, the "Stay signed in" checkbox is removed, and users stay signed in unless they explicitly sign out; users with third-party SSO accessing third-party applications will see an additional account selection page confirming which account they authenticate and what permissions they grant. The FAQ explains that SAML-based apps only get the account selection screen, all major browsers are covered, and users of older browsers or without JavaScript will temporarily see the old page.

## Practical use

Helps G Suite administrators understand the scope of the redesign, when the account selection page appears (browser sign-in state and whether the third-party app sets the hd parameter), and the recommendation to use private browsing windows on shared devices.

## Evidence and limitations

This is a 2017 product announcement reflecting official information at that time; actual interfaces and behavior may differ in the current product.

[Source](https://workspaceupdates.googleblog.com/2017/04/update-refreshing-google-accounts-login.html)
