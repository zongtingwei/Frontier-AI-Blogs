# Qwen3.5-LiveTranslate: From Sound to Sight, From Word to Right

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-19

The blog announces Qwen3.5-LiveTranslate-Flash, a real-time simultaneous interpretation model built on the Qwen3.5-Omni Thinker-Talker architecture that translates using both audio and visual context. Compared with the previous Qwen3-LiveTranslate, input audio and output text languages expand from 18 to 60, and output speech languages from 10 to 29; a Readable Unit streaming strategy lowers average speech-to-speech per-token latency to 2.8 seconds (first-token latency reduced by 3.45 seconds, per-token latency by 1.88 seconds), with real-time cross-language voice cloning and dynamically configurable hotwords (up to 1,000). The blog also reports offline translation accuracy on benchmarks like FLEURS and CoVoST2 above mainstream commercial large speech models, and provides DashScope WebSocket API sample code.

## Practical use

Useful for understanding technical approaches of multimodal simultaneous interpretation (streaming chunked input, Readable Unit granularity control, three voice-cloning modes) and latency optimization; the sample code shows how to access real-time translation via DashScope, including hotword configuration and image frame input, suited to building real-time translation for meetings, livestreams, and online classes.

## Evidence and limitations

Performance figures are officially self-reported, without specific benchmark values or detailed competitor comparison tables; latency and accuracy depend on their test setup and vary by scenario, accent, and terminology density. The visual demos (travel, classical Chinese, visual disambiguation) are official showcase cases, not representative of general performance; API availability should be checked against current Alibaba Cloud documentation.

[Source](https://qwen.ai/blog?id=qwen3.5-livetranslate)
