---
article_id: 5858c729f680f04be101
source_content_hash: 88e7046f8fffd028d3ae01fcaf657158e7eaa8eed653549cdf7a69996844f406
source_summary_hash: fc8587057ed5aa11b0052920e596b7171b631fb92aa35a0d08abf8f76ba6aa16
generated_at: '2026-11-16T12:53:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a one-time use code, generated using a security key, that can be used
  to log in on legacy platforms
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:15+00:00'
  input_hash: a73f390609937ac28baae6e8749d85b1491aba86d31cadbb72503810aaa1af3a
---

# Use security codes to log in where security keys won't work directly

The blog announces a new option for G Suite users to log in using security codes: one-time codes generated with a security key, usable on legacy platforms where security keys aren't directly supported, such as Internet Explorer, Safari, iOS apps, remote desktops, and applications without FIDO support. The feature is on by default for domains enforcing "Any" or "Any except verification codes via text, phone call" 2-Step Verification policies, and off by default for "only security key" domains, where admins can enable it at domain, OU, or group level.

## Practical use

Helps admins evaluate enabling security codes for workflows where security keys cannot be used directly, and shows users the flow for generating and entering codes via g.co/sc on legacy browsers.

## Evidence and limitations

The blog notes that security keys without codes provide maximum phishing protection, so organizations should evaluate needs before enabling; this is a June 2019 notice describing policies and rollout at that time.

[Source](https://workspaceupdates.googleblog.com/2019/06/security-codes-and-security-keys.html)
