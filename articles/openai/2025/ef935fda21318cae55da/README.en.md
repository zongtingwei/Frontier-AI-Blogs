# Introducing next-generation audio models in the API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-20

OpenAI released new API audio models: speech-to-text models gpt-4o-transcribe and gpt-4o-mini-transcribe, and text-to-speech model gpt-4o-mini-tts. The new speech-to-text models achieve lower word error rates (WER) than Whisper v2 and v3 on several benchmarks, including FLEURS (covering over 100 languages), and are more reliable with accents, noisy environments, and varying speech speeds; gains come from mid-training with reinforcement learning, distillation, and high-quality audio datasets. gpt-4o-mini-tts is the first to support instruction-based control of speaking style (e.g., 'speak like a sympathetic customer service agent'), limited to preset voices.

## Practical use

Developers can use this for model selection: gpt-4o-transcribe for high-accuracy transcription (call centers, meeting notes), mini versions for lower cost, gpt-4o-mini-tts for controllable tone and style in speech output, Agents SDK integration for voice agents, and the Realtime API for low-latency speech-to-speech experiences.

## Evidence and limitations

WER results are OpenAI self-reported benchmark figures, not independently verified; model capabilities, API availability, and pricing may change over time (the blog was updated in August 2025 to note Realtime API general availability). The blog gives no specific WER numbers and indicates custom voices remain a future plan rather than an available feature.

[Source](https://openai.com/index/introducing-our-next-generation-audio-models)
