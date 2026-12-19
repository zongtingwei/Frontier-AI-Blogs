# BrowseComp: a benchmark for browsing agents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-10

OpenAI's blog introduces BrowseComp, an open-source benchmark of 1,266 questions with short, unique answers that are hard to find but easy to verify, with topics created by human trainers based on their interests. Questions passed three difficulty checks: they could not be solved by models available at the time (GPT-4o with and without browsing, o1, and an early deep research version), had no answers on the first page of five simple searches, and were hard for others to solve within ten minutes. In validation, human trainers with AI assistants disabled and a two-hour limit solved only 29.2% of questions (with 86.4% matching the reference answers). Model evaluation showed GPT-4o at 0.6% accuracy, 1.9% with browsing, o1 at 9.9%, and Deep Research at 51.5% (that model's training data was specifically targeted at BrowseComp-like tasks); Deep Research with 64 samples per question and best-of-N style aggregation improved accuracy by a further 15%–25%.

## Practical use

Readers can learn the benchmark's question construction method, difficulty criteria, and accuracy figures for various models, and researchers can obtain the benchmark from OpenAI's simple evals GitHub repository to evaluate browsing agents' information-finding ability.

## Evidence and limitations

Questions are limited to short, single-correct answers, and the blog acknowledges the benchmark's relevance to open-ended real user query distributions is unclear. Evaluated models were those available at the time, so results reflect then-current capabilities; Deep Research's training data included BrowseComp-like tasks, possibly inflating its score. The blog also asked that dataset examples not be posted online in text or image form to avoid training-corpus leakage.

[Source](https://openai.com/index/browsecomp)
