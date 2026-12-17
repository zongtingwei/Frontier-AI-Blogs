# gpt-oss-safeguard technical report

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-29

The blog introduces two open-weight reasoning models, gpt-oss-safeguard-120b and gpt-oss-safeguard-20b, fine-tuned from gpt-oss and released under Apache 2.0, designed to label content according to a user-provided policy. The models are text-only, compatible with the Responses API, and support full chain-of-thought, three reasoning effort levels (low, medium, high), and Structured Outputs. OpenAI recommends using them for policy-based content classification rather than directly facing end users, and reports baseline safety evaluations in chat scenarios against the underlying gpt-oss models plus preliminary multilingual chat performance results.

## Practical use

Readers learn the models' design purpose (policy-based content classification), licensing, available features (full chain-of-thought, adjustable reasoning effort, structured outputs), and the scope and conclusions of the official baseline safety evaluations and preliminary multilingual assessments.

## Evidence and limitations

The safety metrics describe chat-scenario performance for a use case OpenAI explicitly says the models are not intended for, and the multilingual evaluation was run in a chat setting, so it does not directly reflect policy-classification performance. The models were trained without additional biological or cybersecurity data, with OpenAI judging that prior worst-case estimates for gpt-oss carry over; the blog provides no specific benchmark numbers.

[Source](https://openai.com/index/gpt-oss-safeguard-technical-report)
