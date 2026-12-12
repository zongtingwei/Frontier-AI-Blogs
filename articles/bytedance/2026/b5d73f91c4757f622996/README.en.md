# Stable-DiffCoder: Pushing the Frontier of Code Diffusion Large Language Model

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/bd62dd537dbaa2bfb9c208d386c28865ad2148ca1143f43d268e66f519de3770.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-01-23

A technical report from Huazhong University of Science and Technology and ByteDance Seed introducing Stable-DiffCoder, an 8B block-diffusion (DLLM) code model. Starting from the AR Seed-Coder checkpoint before annealing, it performs continued pretraining on about 1.3T tokens with small-block diffusion (block size 4), using a custom warmup (capping the maximum corruption level and removing the ELBO loss weight) and block-wise clipped noise schedules (ensuring at least one masked token per block) to stabilize training. Controlled experiments at 2.5B show that a curriculum of AR training first to compress new knowledge, then CPT into small-block diffusion, outperforms directly switching to bidirectional diffusion. Stable-DiffCoder-8B-Base scores 79.3 on HumanEval and 83.6 on MBPP, generally exceeding same-scale AR Seed-Coder; the Instruct version reaches 42.4 on MHPP, 54.8 on BigCodeBench Full, and 60.0 on the CanItEdit editing task, leading among roughly 8B AR and diffusion models. The report argues that diffusion-style random masking acts as data augmentation, especially benefiting low-resource code languages (e.g., C#, PHP) and structured editing tasks.

## Practical use

Valuable for readers interested in diffusion language model training: it offers curriculum design guidance (AR to small-block, then optionally large-block diffusion), warmup stabilization tricks for AR-to-DLLM CPT, and block-wise noise schedule formulas usable for reproducing or designing block-diffusion pipelines; its benchmark tables also provide cross-comparisons of roughly 8B AR and DLLM models.

## Evidence and limitations

Results are mainly limited to the code domain; the report itself notes possibly limited math reasoning and general text abilities. It trails the AR baseline on Aider long-context editing (beyond the 8192 training window), its MBXP multilingual advantage weakens after SFT data supplementation, and it still lags Qwen3-8B on CRUXEval. All scores are self-reported by the report's authors and have not been independently verified.

[Source](https://raw.githubusercontent.com/ByteDance-Seed/Stable-DiffCoder/master/Stable_DiffCoder.pdf)
