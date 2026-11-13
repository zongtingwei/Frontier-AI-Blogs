---
article_id: c24d318bbbd84f99c601
source_content_hash: 08dd5503ea2db005fbfd1c053179d5034cd3cbfb712b63e8374fcb7d9a9d365d
source_summary_hash: 86ba3484407b218c20f18796c2940ec59974d5a44a0164ae35d78be75d1cf846
generated_at: '2026-11-13T10:52:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: They support fast one-step generation by design, while still allowing
  multistep sampling
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:58+00:00'
  input_hash: 04c4a22fd78642c47d9c47c20a443bee208b71693f6bdf095af94c1ecf1fa021
---

# Consistency models

The article introduces consistency models, which map noise directly to data, enabling one-step generation while also allowing multistep sampling to trade compute for quality, and support image inpainting, colorization, and super-resolution without task-specific training. The models can be distilled from pretrained diffusion models or trained standalone; the authors report one-step generation FID of 3.55 on CIFAR-10 and 6.20 on ImageNet 64x64, outperforming existing diffusion distillation methods at the time.

## Practical use

Provides an entry point for research on generative models with few sampling steps, and suggests comparing quality trade-offs across distillation training, standalone training, and multistep sampling.

## Evidence and limitations

The text is a research overview lacking full experimental configuration and reproduction details; FID results on image benchmarks cannot be directly generalized to all data modalities or editing tasks.

[Source](https://openai.com/index/consistency-models)
