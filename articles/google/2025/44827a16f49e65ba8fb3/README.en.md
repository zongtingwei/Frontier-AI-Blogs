# Introducing the Gemini 2.5 Computer Use Model for UI-Controlled Agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-07

Google releases Gemini 2.5 Computer Use, a specialized model built on Gemini 2.5 Pro's visual understanding and reasoning capabilities, enabling agents to interact with graphical user interfaces by clicking, typing and scrolling. The model operates in a screenshot-action loop via the computer_use tool in the Gemini API, supports behind-login operations and end-user confirmation for risky actions. According to official reports, it outperforms leading alternatives on benchmarks including Online-Mind2Web, WebVoyager and AndroidWorld with lower latency (70%+ accuracy, ~225 seconds), optimized primarily for browsers with strong mobile promise and no desktop OS-level optimization yet.

## Practical use

Learn the agent-loop architecture, supported UI actions, safety controls (per-step safety service and system instructions), and how to get started via Google AI Studio and Vertex AI.

## Evidence and limitations

Benchmark numbers are partly self-reported, partly from Browserbase and Google's own evaluations; the model is browser-optimized, desktop OS-level control is not yet optimized, and availability at release was in public preview.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model)
