# Consensus uses GPT-5 and the Responses API to complete weeks of research in minutes

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-23

Consensus built Scholar Agent, a multi-agent research assistant powered by GPT-5 and the Responses API, covering search and synthesis across over 220 million papers. The system uses four specialized agents (planning, searching, reading, analysis) working together, with each answer accompanied by a traceable research context pack. Internal evaluations showed GPT-5 outperforming GPT-4.1, Sonnet 4, and Gemini 2.5 Pro on tool-calling accuracy and planning stability. The product uses a direct-sales strategy for researchers, has over 8 million users, revenue grew 8x in a year, and a Medical Mode for clinicians has launched.

## Practical use

Shows how multi-agent architectures with narrow role assignments can reduce hallucinations, and how context engineering (generating an evidence pack before the answer) is implemented in a research retrieval product; also useful for comparing the Responses API vs. Chat Completions on sub-agent call control, reliability, and cost.

## Evidence and limitations

The content is self-reported by OpenAI and the company; the evaluation comparison lacks third-party verification and specific metrics are not published. The efficiency claim (weeks-long tasks reduced to minutes) is an official report, not independently verified, and product availability and future evolution depend on official updates.

[Source](https://openai.com/index/consensus)
