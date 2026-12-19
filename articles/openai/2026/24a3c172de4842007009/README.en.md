# Advancing voice intelligence with new models in the API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

OpenAI announced three audio models in its API. GPT-Realtime-2 offers GPT-5-level reasoning, parallel tool calls, five reasoning effort levels from minimal to xhigh (default low), and a context window increased from 32K to 128K. GPT-Realtime-Translate translates 70+ input languages into 13 output languages in real time, and GPT-Realtime-Whisper provides low-latency streaming speech-to-text. Benchmarks show GPT-Realtime-2 (high) scores 15.2% higher than GPT-Realtime-1.5 on Big Bench Audio, and (xhigh) 13.8% higher on Audio MultiChallenge. Pricing is $32/$64 per million audio input/output tokens for GPT-Realtime-2, $0.034/min for Translate, and $0.017/min for Whisper.

## Practical use

Developers can use this to pick models for voice assistants, real-time multilingual translation, and live captioning, and to weigh reasoning effort levels, context length, pricing, and safety features (active classifiers, Agents SDK custom guardrails, EU data residency) when planning integration.

## Evidence and limitations

The performance gains come from OpenAI's self-reported audio benchmarks, not independent third-party verification. Use cases from Zillow, Deutsche Telekom, Priceline, and Vimeo are described as in-testing or in-development by partners, with no actual deployment results given, and the Playground demo is time-limited.

[Source](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api)
