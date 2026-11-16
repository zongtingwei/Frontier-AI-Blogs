# Gemini API Introduces Managed Agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-19

The blog introduces Managed Agents in the Gemini API. A single call launches an Antigravity agent based on Gemini 3.5 Flash in an isolated, ephemeral remote Linux environment, where it can reason, call tools, execute code, manage files, and browse the web. Later calls can reuse the environment with files and state intact. Developers can register custom instructions and skills through files such as AGENTS.md and SKILL.md without writing complex orchestration or maintaining sandboxes. The service was rolling out in preview at the time.

## Practical use

It provides a way to prototype managed workflows for data analysis, live web processing, code execution, and slide generation, with templates in Google AI Studio and a separate preview on Gemini Enterprise Agent Platform.

## Evidence and limitations

The feature was still in preview, with no reported stability, latency, cost, or production-scale measurements. Testimonials from a small group of developers appear only as images and do not constitute independent validation.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/managed-agents-gemini-api)
