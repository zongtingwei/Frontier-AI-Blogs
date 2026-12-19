# From better models to faster inference with Etched

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

The blog describes a collaboration between OpenAI and Etched in which a model, given only Etched's programming model and architecture documentation (an architecture not in its training data), wrote a numerically accurate Kimi-K3 Gated MLA kernel within 28 hours and optimized it to 97% of roofline. Building on an implementation already optimized by engineers and AI agents, the model raised per-chip prefill throughput for Kimi-K3-2.8T by 14.2% in 30 hours, and improved DeepSeek-V3.1 671B decode performance by 27%, 49%, and 116% at concurrency C=1, C=16, and C=256 respectively; the Kimi KDA Decode kernel improved 21.25% at concurrency 8.

## Practical use

Useful for understanding the concrete process and quantified results of using AI models to automatically develop and optimize inference kernels for new hardware, for assessing generalization across heterogeneous compute platforms, and as a reference benchmark for improving kernel engineering productivity.

## Evidence and limitations

Results are based on Etched hardware and the specific model version at the time of the blog post, with figures per the official report; optimization depended on measured feedback, and the findings are early demonstration results without long-term validation in training or production environments.

[Source](https://openai.com/index/faster-inference-with-etched)
