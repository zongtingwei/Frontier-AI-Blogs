# Computer-Using Agent

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-23

The blog introduces CUA, a model combining GPT-4o's vision capabilities with advanced reasoning trained via reinforcement learning. It operates GUIs by processing screen pixels and using a virtual mouse and keyboard, completing digital tasks without dedicated APIs. At the time, benchmark results were OSWorld 38.1%, WebArena 58.1%, and WebVoyager 87%, all surpassing prior SOTA but still below human performance (OSWorld 72.4%). CUA was then available as an Operator research preview to US Pro users; the vendor reported lower success rates on unfamiliar UIs and text editing (e.g., 4/10 on html5editor tasks), with higher success on prompts containing detailed step-by-step instructions.

## Practical use

Explains CUA's perception-reasoning-action iterative loop, specific benchmark scores and known strengths and weaknesses, and the layered safety mitigations for misuse, model errors, prompt injection attacks, and frontier risks—useful for assessing the capability limits and safety policies of GUI-operating agents.

## Evidence and limitations

It was a research preview, and the vendor explicitly stated it is not reliable in all scenarios. Benchmark and Operator internal results were self-reported, human scores came from third-party benchmark papers, and validation covered only specific task categories with a limited number of attempts.

[Source](https://openai.com/index/computer-using-agent)
