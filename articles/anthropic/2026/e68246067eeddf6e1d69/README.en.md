# How Claude's text watermark works

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-14

The article explains Anthropic's planned text watermark for Claude, implemented with SynthID-Text: a key and prior context alter the source of randomness in word selection so text shows a statistically detectable pattern, without adding hidden characters or extra tokens. Officials say internal testing found no quality impact, the watermark contains no user identity information, and a private preview of a detection API is being offered to eligible organizations. Supporting files also record Claude's involvement via C2PA metadata.

## Practical use

Helps distinguish text watermarking from general AI text detection and file provenance credentials, and explains why a probabilistic provenance judgment is not proof of authorship or ownership.

## Evidence and limitations

It can only indicate that Claude may have been involved, not that text was human-written, and it cannot identify other models. Short texts, fact-dense content, and light editing are harder to detect, full rewording removes the watermark; quality conclusions come mainly from the company's tests and statements relayed in the article.

[Source](https://www.anthropic.com/news/claude-text-watermark)
