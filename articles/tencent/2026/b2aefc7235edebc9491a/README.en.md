# Introducing Hy4 flash: Ultimate cost-efficiency for everyday productivity

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-16

Tencent released Hy4 flash, a cost-focused multimodal model with 224B total parameters (including 64B Engram), 12B active per token, native multimodality, and 1M context, priced well below Hy4 ($0.070 per million input tokens). It uses hybrid attention, LatentMoE, and Engram, with a KV cache 1/24 of Hy3's; training used Hy4 self-distillation plus reinforcement learning, and inference combines megakernels, 4-bit quantization, and DFly for over 150 tokens/s decoding. Tencent reports that on its internal benchmark WorkIndex, per-task cost is 1/20 of Hy4 and 1/13 of Hy4 preview, with slightly higher task performance than Hy4 preview.

## Practical use

Useful for evaluating low-cost, high-throughput model choices: it explains how hybrid attention, LatentMoE, and Engram reduce KV cache and how 4-bit quantization and megakernels affect decoding speed, and includes real-world results from Tencent's internal WorkBuddy, WeCom, WeChat Pay, and Honor of Kings deployments.

## Evidence and limitations

Cost and performance figures come mainly from Tencent's own WorkIndex benchmark, internal blind tests (85 internal users, 259 tasks), and self-reported evaluations by business teams, with no third-party independent verification; the business-scenario conclusions reflect only those internal evaluations at the time. The free and 50%-off API promotions are time-limited (until November 30).

[Source](https://hunyuan.tencent.com/hy4-flash)
