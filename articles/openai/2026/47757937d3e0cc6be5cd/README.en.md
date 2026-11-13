# Bringing my LED display to life with GPT-Live-1 and Codex

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-23

The author documents using Codex to convert a 128×64 HUB75 LED panel into a voice-interactive display: first identifying the hardware and prototyping on a Mac, then moving an always-on voice and rendering service to a Raspberry Pi. GPT-Live-1 handles interruptible conversation, GPT-5.6 Luna handles retrieval and tool tasks, and a local renderer validates scenes before sending frames via DDP. The article also explains adding image retrieval tools and context handoff so consecutive commands correctly update the display.

## Practical use

Provides an architecture reference for personal projects combining voice and physical devices, showing the division of labor among conversation, tool calls, scene validation, and pixel rendering.

## Evidence and limitations

It is a personal project on specific hardware and a private codebase, with no fully reproducible code, latency, cost, or long-term stability testing. Model and API descriptions reflect the implementation at the time of writing.

[Source](https://developers.openai.com/blog/bringing-my-led-display-to-life)
