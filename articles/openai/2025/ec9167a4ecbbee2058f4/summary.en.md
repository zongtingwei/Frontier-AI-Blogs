---
article_id: ec9167a4ecbbee2058f4
source_content_hash: 04cab31c638ce13266f5b40048d0674f3c35ac181c6092369aed366aab0597aa
source_summary_hash: 0a4c61dfb51fd4e937137abb91f62c844c59d8417206010009318588e83bb802
generated_at: '2026-11-13T10:52:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The incident occurred within Mixpanel’s systems and involved limited
  analytics data related to some users of the API.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:55+00:00'
  input_hash: 15c1f22206a4fc4d21ace55a31b1f5b1be091a2a0aa99085f8e3e3c0c9e81d23
---

# What to know about a recent Mixpanel security incident

OpenAI disclosed that third-party analytics service Mixpanel experienced unauthorized access affecting some API users and a small number of ChatGPT users who had submitted help-center tickets or logged into the developer platform, potentially exposing analytics data such as names, emails, approximate location, and device information. OpenAI stated the incident did not breach its own systems and that chat content, API requests and usage data, passwords, keys, and payment information were not affected; it stopped using Mixpanel, notified affected users, and advised vigilance against phishing and social engineering.

## Practical use

Helps users distinguish leaks of identity and analytics metadata from leaks of account credentials, and understand why official advice focuses on phishing precautions and multi-factor authentication.

## Evidence and limitations

The scope and unaffected data are based on official investigation statements and cannot substitute for individual notifications; the article says no password resets or key rotations are needed because of this incident.

[Source](https://openai.com/index/mixpanel-incident)
