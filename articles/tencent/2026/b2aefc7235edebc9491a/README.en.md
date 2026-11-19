# Introducing Hy4 flash: Ultimate cost-efficiency for everyday productivity

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-16

Tencent released Hy4 flash, a cost-efficient model for everyday tasks with 224B total parameters (including 64B Engram parameters), 12B active parameters per token, native multimodality, and 1M token context, priced below Hy4. Cost reductions come from hybrid attention, LatentMoE, self-distillation, reinforcement learning, and 4-bit quantization; the company-built WorkIndex benchmark shows per-task cost at 1/13 of Hy4 preview with slightly higher performance. The model is available on Tencent Cloud TokenHub, WorkBuddy, Yuanbao and other platforms, with open weights on GitHub and Hugging Face.

## Practical use

Provides architecture specs, pricing, and Tencent's internal benchmark data (efficiency and quality comparisons across WorkBuddy, WeChat Pay, Enterprise WeChat, Honor of Kings, ima, QQ, Marvis), useful for model selection on everyday office tasks; open weights enable local deployment.

## Evidence and limitations

Performance and cost figures come mainly from Tencent's own WorkIndex benchmark and internal blind tests (85 internal users, 259 tasks); business-line gains are company-reported and not independently verified. For complex long-horizon coding tasks, Tencent still recommends Hy4.

[Source](https://hunyuan.tencent.com/hy4-flash)
