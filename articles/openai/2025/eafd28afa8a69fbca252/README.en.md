# How we used Codex to build Sora for Android in 28 days

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-12

The article recounts how four engineers took the Sora Android app from prototype to public release in 28 days using early GPT-5.1-Codex; the team reports consuming roughly 5 billion tokens and estimates 85% of the code was written by Codex. Engineers first fixed the architecture and implemented exemplar features, then had Codex understand existing code, plan, and execute step by step, using the iOS and backend implementations as cross-platform reference. Parallel sessions sped up coding but made decisions, review, and integration the bottleneck, with architecture judgment and real-experience testing kept with humans.

## Practical use

Provides a concrete AI-assisted development workflow: establish architecture and exemplars first, store constraints in AGENTS.md, make implementation plans reviewable, and limit parallel tasks by human feedback and integration capacity.

## Evidence and limitations

The timeline, code share, and 99.9% crash-free rate are team-reported with no controlled comparison, and the project started from an existing iOS app and backend, so gains cannot be extrapolated to other teams. The article notes the Sora product has been unavailable since April 26, 2026, so shipping and tool availability descriptions should be read in historical context.

[Source](https://openai.com/index/shipping-sora-for-android-with-codex)
