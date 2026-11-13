# Detecting and preventing distillation attacks

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-23

Anthropic alleges that DeepSeek, Moonshot, and MiniMax conducted over 16 million interactions with Claude through roughly 24,000 fraudulent accounts to extract capabilities like reasoning, tool use, and coding, attributing the activity via request metadata, network infrastructure, and traffic patterns. The article distinguishes normal distillation from rule-violating capability extraction, describes behavioral detection, intelligence sharing, access controls, and output protections, and makes policy judgments on security risks and export controls.

## Practical use

Gives model-serving operators detection cues such as cross-account coordination, repeated task structures, and capability-concentrated traffic, along with one platform's protective approach.

## Evidence and limitations

The attribution, scale, and violation claims come solely from Anthropic's report, without independently verifiable complete logs; the downstream security risk and export-control arguments are not verified concrete harm outcomes.

[Source](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)
