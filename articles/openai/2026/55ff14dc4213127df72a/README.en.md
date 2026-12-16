# JioStar's chief architect on AI discovery at 500M-user scale

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-11

In an OpenAI Executive Function interview, JioStar chief architect Vijay Seshadri describes building a voice-and-vision conversational assistant inside JioHotstar using the OpenAI API, supporting movie search, match clips, and cricket statistics. The assistant supports 15 languages, launched in roughly eight weeks, and serves over 500 million users with peak concurrent viewership of 72.5 million. The team designed around trade-offs of accuracy, latency, and cost, using a maker-checker pattern with an LLM-as-judge verifier, establishing guardrails before building evaluations, using domain experts to create seed datasets, and Codex to speed up generating test cases.

## Practical use

Offers an engineering reference for moving AI applications from demo to production: defining what the system won't answer, expanding evaluations through feedback loops, monitoring model performance in production rather than just P99 latency, and having executives track outcome metrics rather than input metrics like lines of code.

## Evidence and limitations

The content reflects the interviewee's self-reported experience and views from an Executive Summit interview, with no third-party verification; figures such as platform scale and the claim that over 60% of users use voice are JioStar's own reported numbers. The experience is based on their specific business context and may not generalize to other companies.

[Source](https://openai.com/index/jiostar-vijay-seshadri)
