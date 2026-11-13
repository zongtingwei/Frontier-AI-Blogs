---
article_id: df8f12302a5b421ac186
source_content_hash: 15f88ac97490f1fc5f5dc643e5e8b26d14fa4faf0036165181de54e2f8da2533
source_summary_hash: daa362ac8c2cbbb38fbcaa63cc6b2048a77d0c09900f59b3a0d30007fa84c5dc
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: automated systems can identify potential misuse and return limited
  safety signals
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:50+00:00'
  input_hash: d3ce2dffa781e41568ac79102fed5ac7a48f0fc6d1f0891e9ec688541dcfbfe0
---

# Offering Zero Data Retention for frontier models

The article introduces Private Safety Processing, designed to support zero data retention (ZDR) while identifying potential misuse patterns across relevant interactions without OpenAI personnel accessing underlying content. In ZDR deployments content stays on customer-controlled infrastructure, with an alternative OpenAI encrypted storage option where customers hold the keys; the system returns only limited safety signals. A September 2026 update at the top of the page notes phased rollout to API customers had begun.

## Practical use

Helps enterprises understand the boundaries around content storage, key control, personnel access, and alert handling in cross-interaction safety monitoring, informing privacy and deployment decisions.

## Evidence and limitations

It applies to eligible API customers and cannot be generalized to all products. ZDR does not mean customers store no content or perform no automated analysis; the article offers no full technical implementation or independent audit evidence, and phased rollout does not equal general availability.

[Source](https://openai.com/index/offering-zero-data-retention-for-frontier-models)
