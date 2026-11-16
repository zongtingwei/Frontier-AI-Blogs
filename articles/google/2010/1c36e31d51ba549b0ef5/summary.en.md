---
article_id: 1c36e31d51ba549b0ef5
source_content_hash: edb2e2c7d8ab0c39b2c04593021f3c0fcf4e2ec7bcd6c0c817dcfc933bde78a0
source_summary_hash: 7b39a493ac42d9ed549204e65c40ef140c9046a8159f634f800f18e30f11f79a
generated_at: '2026-11-16T12:46:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you now need to also verify that you actually have permission to forward
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:31+00:00'
  input_hash: d764215c2ab67942c6a28aabd96e039c6f24f5d3c13960987997360c67c32a60
---

# Gmail Now Requires Verification of Forwarding Addresses for Filters and Autoforwarding

The blog announced that Gmail at the time began requiring users to verify they have permission to forward to a target address when setting up a forwarding filter or autoforwarding, similar to address verification for the 'custom from' feature. Premier and Education edition users were exempt for addresses in their own domain, a subdomain of it, or a domain alias configured as part of the Google Apps account; otherwise a verification email was sent to the target address. For the Email Settings API, configuring forwarding to an address requiring verification but not yet verified would fail.

## Practical use

Helps administrators understand the forwarding verification rules at the time, edition-specific exemptions, and how email lists and the Email Settings API were handled.

## Evidence and limitations

This is a historical policy change announcement from May 2010, applying to Standard, Premier, Education, and Partner Editions in all languages supported by Gmail; it does not describe current verification rules.

[Source](https://workspaceupdates.googleblog.com/2010/05/gmail-now-requires-verification-of.html)
