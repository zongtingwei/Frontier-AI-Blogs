# Many-shot jailbreaking

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-02

Anthropic reports a jailbreak technique called many-shot jailbreaking, in which a single prompt contains many faux dialogues (up to 256 tested) in which the assistant appears willing to answer harmful questions, followed by the target harmful question, bypassing safety training. Attack success rates rise as a power law with the number of dialogues—following statistics similar to normal in-context learning—and the attack is more effective on larger models; combining it with other published jailbreaks shortens the required prompt. Mitigations using classification and prompt modification reduced success from 61% to 2% in one case, while simple fine-tuning only delayed the attack.

## Practical use

Helps researchers and model developers understand the new attack surface created by long context windows and available mitigation approaches (such as prompt classification filtering), providing empirical reference for designing and evaluating safety protections for long-context models.

## Evidence and limitations

Findings are self-reported test results on Anthropic's own and other vendors' models, with attack effectiveness varying by model, prompt, and dialogue count. Fine-tuning only delays rather than eliminates the attack, prompt-based mitigations may reduce model usefulness, and the authors note they are still studying the trade-offs and possible attack variants that evade detection.

[Source](https://www.anthropic.com/research/many-shot-jailbreaking)
