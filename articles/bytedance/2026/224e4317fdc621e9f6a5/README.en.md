# SeedRealtime Audio-Visual Full-Duplex LLM Released: Toward Omni-Modal Natural Interaction

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-05

ByteDance Seed released SeedRealtime on 2026-08-05, a natively audio-visual full-duplex LLM that unifies audio, video, and text in one architecture. It supports joint audio-visual understanding (resolving homophone ambiguity via vision and temporal references), proactive interaction (continuously sensing scene changes to offer reminders and interleave tool calls), and natural conversational pacing (deciding when to interject without external VAD, with noise robustness). The company reports end-to-end human evaluations showing that, versus cascaded models, SeedRealtime halves audio-visual conversational pacing issues and significantly improves the likelihood of completing a conversation in a single session.

## Practical use

Offers a view into technical approaches for audio-visual full-duplex interaction with real-scenario examples—recognizing faces and voices at a group dinner, proactive reminders based on visual targets in a museum, and filtering irrelevant chatter while keeping key information in a noisy airport—useful for designing real-time multimodal assistants or evaluating interaction pacing and noise-robustness strategies in full-duplex dialogue systems.

## Evidence and limitations

Performance figures come from vendor-reported end-to-end human evaluations with no third-party benchmarks or comparison details. Capabilities are shown through seven example scenarios without failure rates or scope under extreme noise or overlapping multi-speaker speech, and future directions (lower latency, tool execution) are plans, not implemented features.

[Source](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction)
