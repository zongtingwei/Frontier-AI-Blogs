# Genspark ships no-code personal agents with GPT-4.1 and OpenAI Realtime API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-01

In April 2025, Genspark pivoted from AI search to launch Super Agent, a no-code autonomous agent that can make phone calls, create slideshows, and generate videos. The system orchestrates nine large language models and over 80 integrated tools: GPT-4.1 handles research and structured output (1M token context window, strict JSON output, automatic prompt caching), and GPT-image-1 handles image generation. Its Call For Me feature makes real-time calls via the OpenAI Realtime API with speech-to-speech capabilities, while a shadow model monitors and guides the conversation through a message queue. Officially reported figures include $36M ARR within 45 days, eight major agent features shipped in 70 days, a 20-person team, and no paid advertising.

## Practical use

A useful technical-architecture case study for building no-code agent products on OpenAI's multimodal APIs, covering multi-model orchestration, a two-layer call system design on the Realtime API, and using prompt caching to cut latency and cost in multi-step workflows.

## Evidence and limitations

The growth figures (ARR, shipping speed) are company-reported or relayed from an OpenAI blog, without independent audit. Feature descriptions reflect the state at blog publication and may not reflect current availability; the case is a single example and does not guarantee replicability for similar products.

[Source](https://openai.com/index/genspark)
