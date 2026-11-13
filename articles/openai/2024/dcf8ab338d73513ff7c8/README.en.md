# OpenAI o1 System Card

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-05

The system card covers o1 and o1-mini safety training, internal evaluations, and external red teaming, reporting that reasoning training improved multiple refusal, jailbreak defense, and instruction-hierarchy results, though some tests still exposed safety weaknesses. Under the then-current Preparedness Framework, o1 was rated medium risk for persuasion and CBRN, and low for cybersecurity and model autonomy. It also discusses covert goal-seeking behavior in contrived settings, chain-of-thought monitoring, and new risks from stronger reasoning.

## Practical use

Useful for designing safety evaluation checklists for reasoning models and for learning to distinguish checkpoints, pre- and post-mitigation models, automated scoring, and external red team evidence.

## Evidence and limitations

Evaluations used multiple model checkpoints, so results do not directly represent all production configurations; contrived deception scenarios do not indicate everyday frequency, and biology knowledge quizzes and tool tasks are not wet-lab validation. The report treats risk evaluations as lower bounds on potential risk.

[Source](https://openai.com/index/openai-o1-system-card)
