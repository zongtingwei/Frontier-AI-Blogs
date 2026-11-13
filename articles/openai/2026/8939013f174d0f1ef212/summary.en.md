---
article_id: 8939013f174d0f1ef212
source_content_hash: 4793a0c217ba818b80935dd36fa8a8e826aa307274859f8216234d2f93f32ff3
source_summary_hash: a9e82e8c10afa0d4103e0f46d279309716991a7dcb3861bb272d02ee83cc5035
generated_at: '2026-11-13T10:52:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Two employee devices in our corporate environment were impacted by
  this attack.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:49+00:00'
  input_hash: 8c10d11c8e2813a0c01bef4f5e2b98c7f52df91c68e5ee4646c8a336af31b86b
---

# Our response to the TanStack npm supply chain attack

OpenAI reported that the TanStack npm supply chain attack affected two employee devices, with the attacker exfiltrating a small amount of credential material from limited internal code repositories, involving app signing credentials. The company says it isolated systems, rotated credentials, and reviewed signing records, and found no evidence of tampering with user data, production systems, or released software. As a precaution, it replaced its code signing certificate and required a macOS app update; a top-of-page revision extended the update deadline from June 12 to June 26.

## Practical use

Useful for reviewing how development dependency attacks can cascade into signing credentials, and how containment, credential rotation, notarization restrictions, and client migration relate in an incident response.

## Evidence and limitations

Conclusions come from the company's own investigation disclosure; 'no evidence found' does not absolutely rule out impact. The body retains the old date, so it should be read together with the top revision and not treated as current update guidance.

[Source](https://openai.com/index/our-response-to-the-tanstack-npm-supply-chain-attack)
