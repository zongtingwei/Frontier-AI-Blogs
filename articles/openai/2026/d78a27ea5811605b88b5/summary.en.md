---
article_id: d78a27ea5811605b88b5
source_content_hash: 8d20de740442203fd35b0ac1090576cd3378c1ba703bfbc7bb590380366d74b1
source_summary_hash: 600a0f07949b19dfc67b4dbf63f68a9d128ee594430a4cc62d7b3bd093c57d9b
generated_at: '2026-11-13T10:45:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We have found no evidence that OpenAI products or user data were compromised
  or exposed.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: ae3c676c5995f5f63a4072d75d2eb2cd4af83fef2d3b45bdf8cf90f696e407e3
---

# Our response to the Axios developer tool compromise

OpenAI disclosed that on March 31, 2026, its macOS signing workflow downloaded and executed the malicious Axios 1.14.1; the workflow had access to code-signing certificates and notarization material. The company judged that certificates were likely not exfiltrated but treated them as compromised and rotated them, requiring users to update affected apps by May 8. The investigation found no evidence that user data, products, or released software were compromised, attributing the root cause to the workflow using a floating tag without a minimum publish-age setting for new packages.

## Practical use

A concrete case of assessing signing-credential risk, certificate rotation, notarization verification, and client update arrangements in a software supply chain incident, useful for reviewing build and release pipelines.

## Evidence and limitations

'No evidence found' and 'likely not stolen' are not absolute exclusion; conclusions rest on the investigation at the time, the scope covers the affected macOS apps, and the update deadline and versions are historical remediation requirements.

[Source](https://openai.com/index/axios-developer-tool-compromise)
