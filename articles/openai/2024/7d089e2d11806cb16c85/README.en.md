# The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-19

The article attributes a major vulnerability behind prompt injection and jailbreaks to models failing to adequately distinguish the priority of system instructions from untrusted user and third-party text. The research proposes an explicit instruction hierarchy and corresponding data generation methods that train models to selectively ignore lower-privileged instructions when they conflict. The authors report that applying the method to GPT-3.5 significantly improved robustness, including against attack types unseen in training, with only slight degradation in standard capabilities.

## Practical use

Offers research ideas for application developers on separating trusted instructions from external content and designing training that resists prompt injection.

## Evidence and limitations

The provided page is only a brief research introduction, with no attack set, quantitative metrics, or full experimental setup. Conclusions are limited to the GPT-3.5 experiments reported in the text and cannot be treated as a guarantee of comprehensive defense.

[Source](https://openai.com/index/the-instruction-hierarchy)
