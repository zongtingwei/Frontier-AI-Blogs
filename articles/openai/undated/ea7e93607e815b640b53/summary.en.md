---
article_id: ea7e93607e815b640b53
source_content_hash: d54be61db7fb8b7a093f5f54dc5eb9b8aa2a0d9b567f462fc72f98d11442e026
source_summary_hash: d308d64ce3a9a6a6fd122ba61174e5269365d56a9c34ede392668f89a4dc5286
generated_at: '2026-11-13T10:53:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The new framework included component-specific evaluations to test individual
  parts of the system
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:59+00:00'
  input_hash: c47feb53916b0e2e99de7098f963c9192a7fc5478e6e2437763ebd7a30617dcf
---

# Zalando boosts the customer experience with its Assistant, powered by GPT-4o mini

The article describes how Zalando improved its shopping assistant's evaluation process while migrating the model from GPT-3.5 to GPT-4o mini, using component-level evaluations and clearer few-shot scoring examples to enable targeted optimization. Per the official case study, compared with the previous version, product clicks in recommendation carousels rose 23%, wishlist additions rose 41%, and recommendations rated unhelpful fell 5%. The assistant then expanded to 25 markets, with traffic growing 12x without a significant increase in spending.

## Practical use

An implementation reference for multilingual recommendation systems: refine evaluations first, then migrate the model, especially for separately checking routing and response-generation quality.

## Evidence and limitations

The data comes from a corporate case study without disclosed sample sizes, observation periods, or experimental controls. The model and evaluation process changed simultaneously, so their contributions cannot be separated, and engagement growth does not equal sales growth.

[Source](https://openai.com/index/zalando)
