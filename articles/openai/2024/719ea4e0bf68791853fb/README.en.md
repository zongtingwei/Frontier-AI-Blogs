# Healthify

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-13

Indian health platform Healthify partnered with OpenAI to improve health tracking and AI coaching. Its existing Snap food-photo recognition (~80% accurate on single Indian foods, poor with multiple foods) and AI nutritionist Ria faced performance and scaling bottlenecks. After adopting GPT-4 Vision, GPT-4, Whisper, GPT-3.5, GPT-4 Turbo, and Embeddings, Snap reached human-level recognition accuracy, food-logging frequency rose 50%, Ria conversations doubled in length, coach response time halved, and client engagement increased 18%; the team plans to expand to 20 countries within the year.

## Practical use

Shows concrete integration of LLMs, vision models, and Embeddings (cosine-similarity food-name matching) in health tracking, with measured results—a reference for replacing self-built CNN/NLU pipelines with AI.

## Evidence and limitations

Data comes from Healthify's own reports and a Stanford study based on its data, i.e., company-reported results; the 50% fitness impact and weight-loss outcomes are correlational and projected, not clinical trial results, and the 'one million lives saved' figure is a CEO's risk-adjusted estimate, not measured.

[Source](https://openai.com/index/healthify)
