# How Amplitude ships product improvements in 1–2 days with OpenAI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-12

Amplitude's proactive product agent Wave is roughly 80% built on OpenAI models (GPT-6.1 Sol, GPT-6 Luna, and GPT-Image-2.5 Flare), analyzing session replays, data, and code to find improvement opportunities, generate technical plans, then hand off to coding agents like Codex and measure impact. In a homepage case study, Wave noticed users bypassing generic suggestion cards and personalized them based on recent activity, raising card sends 160% versus control within a day. Amplitude reports task-specific evaluations scoring GPT-6.1 Sol 4.06/5 on survey-style benchmarks and estimates release time shrinking from about a month to 1–2 days.

## Practical use

Shows a multi-model agent workflow design (reasoning, low-cost scanning, image mockups) plus the full pipeline from opportunity discovery to coding-agent handoff with A/B validation, useful as a reference for product agent architecture and model selection evaluation.

## Evidence and limitations

Data comes from Amplitude's self-reported internal evaluations and a single homepage case; customer-side statistics are interpolated from milestones and labeled illustrative. Wave was in beta, so results like the 160% lift are not guaranteed to generalize.

[Source](https://openai.com/business/customer-stories/amplitude)
