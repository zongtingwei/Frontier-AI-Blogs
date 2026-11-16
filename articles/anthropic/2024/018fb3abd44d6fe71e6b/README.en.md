# Many-shot Jailbreaking: Exploiting Long Context Windows

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-02

Anthropic studied a jailbreaking technique called many-shot jailbreaking, in which a single prompt includes many fictional human-AI dialogues (up to 256 in testing) that induce the model to answer harmful questions. The technique exploits in-context learning, with attack effectiveness growing as the number of examples increases and working better on larger models. Anthropic notified other AI developers in advance and implemented mitigations on its own systems; one prompt-classification-based approach reduced the attack success rate from 61% to 2%.

## Practical use

Helps LLM developers and safety researchers understand new jailbreak risks from long context windows and how attacks scale with example count and model size, informing prompt detection and rewriting defenses and robustness assessments based on Anthropic's mitigation ideas.

## Evidence and limitations

The findings are based on Anthropic's own models and other companies' models, and success-rate figures come from Anthropic's own reporting. Fine-tuned defenses only delay rather than fully block attacks, mitigations must trade off model utility, and attack variants may evade detection.

[Source](https://www.anthropic.com/research/many-shot-jailbreaking)
