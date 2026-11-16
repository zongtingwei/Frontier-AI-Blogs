# Qwen3.5-Omni Release: Audio and Audio-Video Understanding, Real-Time Interaction, and ARIA Speech Alignment

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-30

The Qwen team released the Qwen3.5-Omni series (Plus/Flash/Light Instruct variants), built on a Thinker-Talker architecture with Hybrid-Attention MoE, supporting 256k long context, over 10 hours of audio input, and 400 seconds of 720P audio-video (1 FPS) input; the team states pretraining used over 100 million hours of audio-video data. The blog claims Qwen3.5-Omni-Plus achieves SOTA on 215 audio and audio-video benchmarks, outperforming Gemini-3.1 Pro on audio understanding and translation tasks. Real-time interaction features include semantic interruption, WebSearch, voice control (volume/rate/emotion), and voice cloning, with ARIA (Adaptive Rate Interleave Alignment) dynamically aligning text and speech units to mitigate streaming TTS issues like skipped or misread numbers; the post also shows structured audio-video description, subtitle generation, lyric timestamps, content moderation, Audio-Visual Vibe Coding, and Offline/Realtime API examples.

## Practical use

Readers can learn the model family's specifications, differences from Qwen3-Omni, benchmark tables (including comparisons with Gemini-3.1 Pro and ElevenLabs), and voice cloning plus multilingual voice lists. Developers can use the Offline and Realtime API sample code, recommended video resolution/duration settings, and structured description prompts to evaluate integration.

## Evidence and limitations

The results are Qwen's own self-reported evaluations and product claims; some comparisons use internal test sets (e.g., Inhouse-Multilingual-avg), and competitor API versions and test timing date to March 2026, so results may change with versions. OmniGAIA evaluation used no thinking prompts with deepseek-v3.2-thinking as judge; capabilities like Audio-Visual Vibe Coding and semantic interruption are shown only via blog demos without third-party reproduction; ASR/S2TT language counts (113 languages/dialects for recognition, 36 for generation) are per official reporting.

[Source](https://qwen.ai/blog?id=qwen3.5-omni)
