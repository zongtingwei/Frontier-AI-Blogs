---
article_id: 28d12f157617e7da4a2c
source_content_hash: 6a971971689424bf4fec94ef4768834144c79a6e78a0e51ffb87a09cedba6832
source_summary_hash: ef40367cb1daaa66d89b3bb39c2d72cbe8fc0bbbfd08db99a0e6d37f2a5a1ca8
generated_at: '2026-11-16T07:19:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we gathered feedback from 50+ products and scaled up post-training
  with higher quality data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:33+00:00'
  input_hash: 2c63a2586394e16908ef5fff78fb9fe8022493ffa8cada49d0abc79ae18d5c5c
---

# Introducing Hy3

Tencent Hunyuan released Hy3, building on the April preview with expanded high-quality post-training data and strengthened RL training; the company claims performance comparable to flagship open-source models with 2-5x more parameters. In blind tests, 270 experts scored Hy3 2.67/4 on real work tasks versus GLM-5.1's 2.51/4. Tencent also reports internal product improvements: hallucination rate dropped from 12.5% to 5.4%, multi-turn test question rate from 17.4% to 7.9%, and WorkBuddy task success rose from 72% to 90% with 34% lower average completion time. The model is open-sourced under Apache 2.0, with API pricing of 1 yuan per million input tokens, 4 yuan output, and 0.25 yuan cached input.

## Practical use

Provides Hy3's officially claimed capabilities, specific benchmark numbers, and pricing for model selection and trialing in code generation, office automation, and customer service. Open weights are available on GitHub, HuggingFace, ModelScope, and AtomGit.

## Evidence and limitations

All figures are Tencent-reported internal evaluations and product statistics, not verified by third parties; benchmark charts are images that cannot be checked against specific values. Comparison targets GLM-5.1/GLM-5.2, scaffolding details, and model parameter sizes are not fully specified.

[Source](https://hunyuan.tencent.com/hy3)
