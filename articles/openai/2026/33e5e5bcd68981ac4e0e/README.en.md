# Why SWE-bench Verified no longer measures frontier coding capabilities

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-23

OpenAI identifies two problems with SWE-bench Verified: flawed tests and training data contamination. Auditing 138 problems the model frequently failed (27.6% of the dataset), it found 59.4% had flawed tests—35.5% overly narrow tests rejecting correct solutions and 18.8% overly broad tests checking unspecified functionality. Automated probing also showed GPT-5.2, Claude Opus 4.5, and Gemini 3 Flash could reproduce gold patches or original problem details, indicating training exposure; benchmark scores rose only from 74.9% to 80.9% over six months.

## Practical use

Explains the specific evidence and audit methodology behind OpenAI's decision to stop reporting SWE-bench Verified, and offers a reference for benchmark design and contamination detection; OpenAI recommends switching to SWE-bench Pro and privately held evaluations such as GDPVal.

## Evidence and limitations

The audit covered only 138 problems o3 did not stably solve, judged by human annotation, so conclusions apply to that subset; contamination probing used non-reasoning models with capability gaps. The analysis is OpenAI's self-reported work, and even SWE-bench Pro is acknowledged to be imperfect with a few contamination cases.

[Source](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)
