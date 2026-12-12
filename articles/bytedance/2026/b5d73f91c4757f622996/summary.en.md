---
article_id: b5d73f91c4757f622996
source_content_hash: 304a1f1cf4e6a5d7b6a632f3e13cc68a7d9cf0142844a9f19c4a2d7a8f65e3c6
source_summary_hash: e21e536ada038a63159d709ff5695d9a79b10605d8ede41aec8ed42b6f1348b4
generated_at: '2026-12-11T03:20:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Starting from the AR Seed-Coder checkpoint before annealing, we perform
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:16+00:00'
  input_hash: baba549376d9a5f0b819dd92c95549853574ab8820aaa6ac97da1fb260efe123
---

# Stable-DiffCoder: Pushing the Frontier of Code Diffusion Large Language Model

A technical report from Huazhong University of Science and Technology and ByteDance Seed introducing Stable-DiffCoder, an 8B block-diffusion (DLLM) code model. Starting from the AR Seed-Coder checkpoint before annealing, it performs continued pretraining on about 1.3T tokens with small-block diffusion (block size 4), using a custom warmup (capping the maximum corruption level and removing the ELBO loss weight) and block-wise clipped noise schedules (ensuring at least one masked token per block) to stabilize training. Controlled experiments at 2.5B show that a curriculum of AR training first to compress new knowledge, then CPT into small-block diffusion, outperforms directly switching to bidirectional diffusion. Stable-DiffCoder-8B-Base scores 79.3 on HumanEval and 83.6 on MBPP, generally exceeding same-scale AR Seed-Coder; the Instruct version reaches 42.4 on MHPP, 54.8 on BigCodeBench Full, and 60.0 on the CanItEdit editing task, leading among roughly 8B AR and diffusion models. The report argues that diffusion-style random masking acts as data augmentation, especially benefiting low-resource code languages (e.g., C#, PHP) and structured editing tasks.

## Practical use

Valuable for readers interested in diffusion language model training: it offers curriculum design guidance (AR to small-block, then optionally large-block diffusion), warmup stabilization tricks for AR-to-DLLM CPT, and block-wise noise schedule formulas usable for reproducing or designing block-diffusion pipelines; its benchmark tables also provide cross-comparisons of roughly 8B AR and DLLM models.

## Evidence and limitations

Results are mainly limited to the code domain; the report itself notes possibly limited math reasoning and general text abilities. It trails the AR baseline on Aider long-context editing (beyond the 8192 training window), its MBXP multilingual advantage weakens after SFT data supplementation, and it still lags Qwen3-8B on CRUXEval. All scores are self-reported by the report's authors and have not been independently verified.

[Source](https://raw.githubusercontent.com/ByteDance-Seed/Stable-DiffCoder/master/Stable_DiffCoder.pdf)
