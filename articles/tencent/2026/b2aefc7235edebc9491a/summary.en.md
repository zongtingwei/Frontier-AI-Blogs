---
article_id: b2aefc7235edebc9491a
source_content_hash: 5c2fec271db6de25ed1104e47fc9997e7cf6703f4bc04204542b990b1c85e8f5
source_summary_hash: 6c11e64cc11380870d4a149ac3849cd8d2d857b7be5567c82379dd301e2e7537
generated_at: '2026-11-16T07:20:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In a blind evaluation with 85 internal WorkBuddy users across 259 tasks
  spanning 27 categories,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:21:01+00:00'
  input_hash: 99ff623c6a84d4f8737b212c6c02225e3bb6e761472d3c650dd1e6142991de09
---

# Introducing Hy4 flash: Ultimate cost-efficiency for everyday productivity

The blog introduces Hy4 flash, a low-cost multimodal model with 224 billion total parameters and 12 billion activated per token, supporting native multimodality and one-million-token context. It combines hybrid attention, LatentMoE, Engram, self-distillation, and reinforcement learning; officially reported results include a 50% reduction in average output tokens and decoding above 150 tokens/s. In the internal WorkIndex benchmark, its average cost per task was 1/20 of Hy4's, and in a blind test of 259 tasks with 85 internal users, satisfaction was close to Claude Haiku 5.5 with the shortest completion time among evaluated models.

## Practical use

Useful for model selection for tasks like document processing, slide creation, retrieval, and computer operation, especially when comparing delivery quality, completion time, and per-task cost; the blog still recommends Hy4 for complex, long-horizon software engineering tasks.

## Evidence and limitations

Performance and efficiency figures come from official sources and internal business evaluations and cannot be directly generalized to other tasks or deployment environments; WorkIndex cost figures and business-scenario metrics use different evaluation methodologies. Pricing, discounts, and platform access reflect statements at launch, and open weights are only a plan in the text.

[Source](https://hunyuan.tencent.com/hy4-flash)
