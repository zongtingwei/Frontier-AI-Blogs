# Emergent Tool Use from Multi-Agent Interaction

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-17

In a simulated hide-and-seek environment, agents trained only on team goals of hiding and seeking gradually developed up to six strategies and counter-strategies, including using objects to build shelters. The study used self-play with PPO, found that large-scale training was important for advancing through strategy phases, and compared the automatic curriculum arising from competition with count-based exploration. Although hide-and-seek pretraining performed better on several transfer tasks, it did not significantly improve overall performance or convergence time.

## Practical use

Offers experimental ideas for studying how multi-agent competition produces skills, and shows that skill reuse should be tested via transfer tasks rather than judging progress by complex behavior in the original environment alone.

## Evidence and limitations

Results come from a specific physics simulator, and agents may exploit environment or engine quirks; transfer benefits were limited, and whether such training yields general skills in more complex environments remains a research hypothesis.

[Source](https://openai.com/index/emergent-tool-use)
