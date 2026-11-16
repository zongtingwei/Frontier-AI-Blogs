---
article_id: 8d3c3adf477e1edf44ad
source_content_hash: 3411bf53c0126f30c34feadfdb0f142149070de2c33ae149769d5d82d0f108ee
source_summary_hash: 58890cc4b4611682dea5db003e50404c0723e77a5a2ff4085a71842daf0b7cdc
generated_at: '2026-11-16T12:53:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: employee IDs are more difficult to guess and phish than many types
  of identity challenges
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:04+00:00'
  input_hash: b5ef7d10bb46896e02996bb4211b6b1815c0c0756acfec44ace229ea3d67cc1f
---

# G Suite adds employee ID login challenge

The blog announces a new G Suite login challenge: users may be asked to verify their identity by providing their employee ID at sign-in, protecting against hijacking attempts since employee IDs are harder to guess or phish. Admins can populate employee IDs three ways: uploading directly to the Admin console, using Google Cloud Directory Sync to pull from Active Directory or LDAP, or using the Admin SDK Directory API to fill the externalIds[].type organization field; the challenge is off by default and must be enabled in the Admin console. Users with two-step verification enabled will not see this challenge.

## Practical use

Helps admins decide whether to enable the employee ID login challenge and understand deployment prerequisites (employee IDs must first be added) and user notification considerations.

## Evidence and limitations

This is a July 2018 product update announcement describing G Suite functionality at the time; applicability to current versions should be checked in official documentation.

[Source](https://workspaceupdates.googleblog.com/2018/07/employee-id-login-challenge-g-suite.html)
