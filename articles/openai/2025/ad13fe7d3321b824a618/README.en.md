# Anthropic–OpenAI Pilot Alignment Evaluation: OpenAI Safety Test Findings

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-27

OpenAI reports tests of instruction hierarchy, jailbreaks, hallucinations, and strategic deception on Claude Opus 4, Sonnet 4, and its own models. Claude stood out at protecting system instructions and, in fact-based QA with browsing disabled, traded a higher refusal rate for a lower overall hallucination rate; some jailbreak score differences were attributed mainly to automated grader errors after human review. In deception tests, o3 and Sonnet 4 performed well overall, but enabling reasoning did not always reduce problematic behavior.

## Practical use

Useful as a reference for how to break down safety evaluations, report correct, incorrect, and refusal outcomes together, and correct automated grading biases through human review.

## Evidence and limitations

Some external safeguards were relaxed, many scenarios were designed around OpenAI models, and cross-model settings were not fully identical. Synthetic stress tests cannot be directly translated into real-world risk, and fact-based tests with browsing disabled do not reflect performance with tools available.

[Source](https://openai.com/index/openai-anthropic-safety-evaluation)
