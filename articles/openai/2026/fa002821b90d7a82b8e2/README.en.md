# Parloa builds service agents customers want to talk to

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

Berlin-based Parloa built its AI Agent Management Platform (AMP) on OpenAI models (GPT-5.4, GPT-4.1, GPT-5-mini), letting non-technical enterprise staff define agent behavior in natural language, connect internal systems, and deploy voice customer service agents. Before launch, agents are tested via model-simulated customer conversations, evaluated with a mix of LLM-as-a-judge and deterministic rules, and tasks like authentication and booking are split into sub-agents with deterministic controls. The voice pipeline is evaluated separately for speech-to-text (word error rate), text-to-speech (blind listening tests), and speech-to-speech models, with multilingual benchmarks; one global travel company saw a 80% reduction in human handoff requests after deployment.

## Practical use

Offers a reference for designing, deploying, and evaluating enterprise voice AI customer service agents, including combined simulated testing, LLM review, and deterministic controls, plus per-stage voice pipeline metrics useful for customer service automation architecture.

## Evidence and limitations

The content is an OpenAI official case study of Parloa; efficiency figures such as the 80% reduction in handoffs are company-reported and independently unverified. Speech-to-speech models were still being assessed for production readiness at the time, and results come from deployments in retail, travel, and insurance, so they may not generalize to other settings.

[Source](https://openai.com/index/parloa)
