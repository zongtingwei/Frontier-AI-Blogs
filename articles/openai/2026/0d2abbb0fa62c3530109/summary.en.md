---
article_id: 0d2abbb0fa62c3530109
source_content_hash: 4cb0a44cb2252e564c8be0e1936f83100648c563e7db9340d4bac8403306da4c
source_summary_hash: 56fa1542a78724ee4c1e3c4bbe4eaeb649c73a1f77f034ba2dce956b1faca1f8
generated_at: '2026-11-13T10:48:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we check whether that URL matches a URL previously observed by the
  independent index.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: 5facf7068151c60c991888f76fed00f97533d1ae84118edad2c7f11586fa49d1
---

# Keeping your data safe when an AI agent clicks a link

The article explains that attackers can use prompt injection to make a model write private information into URLs, then exfiltrate it via web requests or image loads; checking domains alone is insufficient against issues like redirects. The described mitigation compares the specific URL to be visited against an independent public web index that does not touch user data. URLs already observed by the index load automatically, while unverified ones require falling back to the source or the user opening them after a warning.

## Practical use

Helps developers understand that URLs themselves are a data-exfiltration channel, and offers a reference for designing address verification and user confirmation mechanisms in automated browsing tools.

## Evidence and limitations

The mechanism only addresses silent user-data exfiltration via URLs; it does not guarantee webpages are trustworthy or fully defend against prompt injection, and the article gives no block rate or false positive rate.

[Source](https://openai.com/index/ai-agent-link-safety)
