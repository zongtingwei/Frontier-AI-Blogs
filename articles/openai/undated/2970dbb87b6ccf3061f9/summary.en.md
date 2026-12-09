---
article_id: 2970dbb87b6ccf3061f9
source_content_hash: 7ae368972070f03cbbae5e38dda8af99a64d69258eb16128f0fc922d5781dcb8
source_summary_hash: f5fa5fad7bde5b39ddc6c1b5efc4df07e698eb5eaf3a43468b066a2dabd5e500
generated_at: '2026-12-09T01:07:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: has decreased by a factor of 44x between 2012 and 2019
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:08:28+00:00'
  input_hash: f38c22f88992bcd73f03fefcc83d953e84569d357f0e42f2556e48f9d0e2f674
---

# Measuring the Algorithmic Efficiency of Neural Networks

An OpenAI technical report by Danny Hernandez and Tom Brown quantifies algorithmic progress as the decline in training compute (FLOPs) needed to reach an existing performance level. Using PyTorch example models and open-source implementations, trained uniformly with SGD (batch 256, momentum 0.9, weight decay 1e-4, 90 epochs), the report measures total FLOPs to reach 79.1% ImageNet top-5 accuracy (AlexNet level). From 2012 to 2019, required compute fell 44x—algorithmic efficiency doubling roughly every 16 months, faster than Moore's law (11x)—while the ResNet-50 level showed a 10x gain (doubling about every 17 months). Gains are decomposed into fewer epochs and lower per-epoch FLOPs (e.g., EfficientNet-b0 contributing 22x and 2.0x); other results include Transformers saving 61x over Seq2Seq and 9x over GNMT on WMT-14 translation, Go 8x, and Dota 5x (the latter two short-horizon, single-team, different mechanisms). The report infers inference efficiency gains similar to training and estimates a 7.5-million-fold growth in effective training compute of the largest AI experiments from 2012-2018 (the 300,000x from AI and Compute times ~25x algorithmic efficiency), acknowledging this is speculative. The 44x gain is attributed mainly to sparsity, batch normalization, residual connections, architecture search, and proper scaling, but without systematic ablation.

## Practical use

Useful for understanding training FLOPs at fixed performance as a quantifiable metric of algorithmic progress, offering concrete methods and data tables (appendix maps teraflop/s-days to accuracy per model) for comparing architecture efficiency and decomposing data vs. per-step compute efficiency. It gives benchmark numbers and methodology for AI-progress measurement research, policy writing, or investment analysis.

## Evidence and limitations

Few data points, concentrated on heavily funded tasks with acknowledged progress (image classification, machine translation, games); generalization to other AI tasks is an open question, and the report notes its method likely underestimates progress since breakthrough first implementations (AlexNet, AlphaGo) are excluded. Analysis counts only final training-run FLOPs (not total R&D cost, low-precision compute, or GPU utilization gains), results are sensitive to the chosen performance level (62-epoch AlexNet would yield 30x instead of 44x), Go/Dota data reflect short single-team efforts unlike long-term community trends, and the 7.5-million-fold estimate partly depends on the AI and Compute trend and is described as speculative.

[Source](https://arxiv.org/pdf/2005.04305)
