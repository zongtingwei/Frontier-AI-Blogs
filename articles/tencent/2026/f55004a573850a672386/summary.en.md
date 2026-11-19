---
article_id: f55004a573850a672386
source_content_hash: bcf0befacd49e1cd8d8187ea916786422a7359c5fbc6ce738fa471da4e94906e
source_summary_hash: 36949948a16676018ffae5f6d6b37d3deb8c9cbae02747eee33876c7d56ffdd8
generated_at: '2026-11-19T07:34:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a next-generation large language model with 770B total parameters and
  49B active parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T07:35:39+00:00'
  input_hash: df2925de0f62900601c20614e4df0018382d8ae9995faa05e6b161f2db058a5d
---

# Tencent Releases and Open-Sources Tencent Hy4 Preview

Tencent has released and open-sourced Tencent Hy4 preview, a large language model with 770B total parameters and 49B active parameters and a context window exceeding 1M tokens, aimed at coding, office work, and research productivity tasks. In Tencent's internal blind test, 163 experts rated 203 engineering tasks, with Hy4 preview averaging 2.99/4.00, slightly above GLM-5.3 (2.92) and Kimi K3 (2.94). The model contributed to automated optimization of its own training methods, data strategy, and operators, and inference-system optimizations such as operator fusion raised end-to-end throughput 31.8% over baseline; API pricing is $0.834/M input tokens, $2.501/M output tokens, and $0.042 for cache hits.

## Practical use

Readers learn the model's parameter scale, context length, capability scope, API pricing, and access options (open source, WorkBuddy, CodeBuddy, Tencent Cloud TokenHub, OpenRouter), helping evaluate trials in coding, office automation, game prototyping, and research scenarios.

## Evidence and limitations

Key capability figures are Tencent-reported: the blind test is an internal evaluation, the 31.8% throughput gain is a company-reported inference result, and neither has independent third-party verification. The 'top open-source model tier' positioning lacks specific public benchmark data, and claims about game prototyping and research abilities come without detailed evaluation details.

[Source](https://www.tencent.com/tencent-releases-and-open-sources-tencent-hy4-preview)
