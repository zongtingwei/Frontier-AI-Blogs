# Introducing Lockdown Mode and Elevated Risk labels in ChatGPT

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-13

OpenAI introduced two protections against prompt injection attacks in ChatGPT. An optional Lockdown Mode deterministically disables or restricts externally connected features—web browsing, image support, Deep Research, Agent Mode, file downloads—to reduce data exfiltration risk, with browsing limited to cached content. A unified 'Elevated Risk' label for ChatGPT, ChatGPT Atlas, and Codex flags features that may carry additional risk. The mode initially rolled out to Enterprise, Edu, Healthcare, and Teachers plans; a June 4, 2026 update extended it to individual accounts and self-serve Business accounts.

## Practical use

Helps evaluate whether to enable Lockdown Mode in high-security scenarios, understand which features are restricted or disabled, and how admins can enable it per workspace via role settings; the Elevated Risk label also informs developers configuring features like Codex web access.

## Evidence and limitations

This is an official OpenAI product announcement, so protection effectiveness is vendor-reported with no quantitative evaluations or attack-test data; feature availability and settings paths may change over time, so official docs should be consulted.

[Source](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt)
