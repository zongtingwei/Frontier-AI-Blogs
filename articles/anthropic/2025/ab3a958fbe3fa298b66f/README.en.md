# Mitigating the risk of prompt injections in browser use

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-24

Anthropic describes how prompt injection threatens browser agents: untrusted content like web pages, ads, and scripts can embed malicious instructions that hijack agents into actions such as exfiltrating email. Defenses include reinforcement learning to refuse malicious instructions, classifiers that scan untrusted content, and ongoing human red-teaming. On Anthropic's internal adaptive Best-of-N attacker evaluation, attack success rates fell to 2.0% (Sonnet 4), 1.9% (Sonnet 4.5), 2.4% (Haiku 4.5), and 1.4% (Opus 4.5), the lowest; based on this, Claude for Chrome expanded from research preview to a beta for Max plan users.

## Practical use

Useful for understanding the prompt-injection attack surface of browser agents, the three-layer defense approach (training, classifiers, red teaming), and quantitative comparisons across models and defenses when assessing deployment risk.

## Evidence and limitations

Results come from Anthropic's own internal adaptive attacker evaluation (~2,200 to 3,200 attempts per model), not a public third-party benchmark. Anthropic itself notes that a ~1% attack success rate still represents substantial risk, and prompt injection remains unsolved.

[Source](https://www.anthropic.com/research/prompt-injection-defenses)
