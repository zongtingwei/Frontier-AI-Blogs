# How Claude's text watermark works

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-14

Future Claude models will embed watermarks in generated text to help judge the likelihood that Claude was involved in writing it, in line with the EU AI Act. The method builds on SynthID-Text, published by Google DeepMind in Nature in 2024, which changes the source of randomness only when multiple candidate tokens are equally plausible, producing a detectable pattern via a secret key. Anthropic states the watermark does not affect output quality or price and contains no user identity information, notes watermarks are sparser in code and factual passages, and is launching a private preview of a detection API for qualified organizations such as regulators, media, and researchers.

## Practical use

Helps readers understand how the watermark is embedded, which text types have sparse watermarks (factual statements, proofreading, code), who can access the detection API, and its limits (a full rewrite can remove it).

## Evidence and limitations

This is Anthropic's own description, with effectiveness and quality impact based on its internal tests and the Google DeepMind paper. The watermark can only estimate the likelihood of Claude's involvement—it cannot confirm human writing or distinguish other AI, detection is unreliable on small samples, and the API is limited at launch to qualified organizations required by EU rules.

[Source](https://www.anthropic.com/news/claude-text-watermark)
