# OpenAI o3-mini

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-31

OpenAI released o3-mini in January 2025 as the most cost-efficient small model in its reasoning series, focused on science, math, and coding. It is the first small reasoning model to support function calling, Structured Outputs, and developer messages, offers low/medium/high reasoning effort levels, and does not support vision. Evaluations showed the medium setting approaching o1 on AIME, GPQA, and Codeforces; external testers preferred its answers over o1-mini 56% of the time, major errors dropped 39%, and responses were 24% faster (7.7s vs 10.16s average).

## Practical use

Provides launch-time performance data, reasoning-effort differences, API availability (tier 3-5 developers; Chat Completions, Assistants, Batch API), and the safety evaluation method (deliberative alignment), useful for comparing small reasoning models' capability and latency at the time.

## Evidence and limitations

Figures are official self-reported results from launch; the FrontierMath number was preliminary, and the SWE-bench Verified result used a fixed 477-problem subset. The blog notes o3-mini is now deprecated in the API, so access details reflect the January 2025 release state.

[Source](https://openai.com/index/openai-o3-mini)
