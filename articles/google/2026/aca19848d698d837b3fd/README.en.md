# Gemini Live 1 and Gemini Live Duplex 1 Real-Time Audio-Visual Conversation Models

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-16

The blog introduces two models based on Gemini 4 Live: Live 1 targets production voice agents across more than 70 languages and 2,000 voices, while the primarily English-optimized Duplex 1 can see, listen, and speak simultaneously, with listening cues and bidirectional interruption. Google reports an 88.4% Full-Duplex-Bench v1.5 average for Duplex 1 and an increase in Live 1's Tau-Bench 3.0 Voice task completion from 79.2% to 88.0%; it also introduces LiveAV-Bench for joint real-time audio-visual evaluation, while both models offer a 95% discount on cached input tokens and SynthID audio watermarks.

## Practical use

Developers could then use Google AI Studio, the Live Interactions API, and related integrations to build real-time collaborators or production voice agents. Live 1 was also rolling out to Gemini Live on mobile, supporting multilingual task execution and continuous audio-visual interaction.

## Evidence and limitations

Rankings and scores come from company-cited leaderboards and evaluations and do not establish performance in every real-world setting. Duplex 1 is primarily optimized for English, LiveAV-Bench is newly introduced, and continuous streams raise safety issues such as inadvertently affirming harmful content and real-time monitoring, warranting review of the model cards.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1)
