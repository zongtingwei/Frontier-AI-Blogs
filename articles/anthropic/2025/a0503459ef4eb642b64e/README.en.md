# Believe It or Not: How Deeply do LLMs Believe Implanted Facts?

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-21

The research measures "belief depth" along three dimensions—generalized use, robustness to challenges, and internal representations—comparing prompting, localized weight editing, and synthetic document finetuning (SDF). Experiments found that prompting can make implanted facts usable in indirect tasks but is fragile under challenge, while localized edits struggle to produce coherent generalization; SDF more often yields persistent, generalizable behavior changes, but facts that clearly contradict basic world knowledge remain brittle and can be distinguished by internal probes.

## Practical use

Provides a research framework for evaluating whether knowledge editing goes beyond direct question-answering memorization, adaptable via its combination of downstream tasks, adversarial challenges, and internal probes to design validation workflows.

## Evidence and limitations

"Belief" in the study is a functional operational definition, and the tests mainly cover simple facts, not complex knowledge systems or value preferences; adversarial probes can still distinguish most implanted facts, and SDF succeeds only partially.

[Source](https://alignment.anthropic.com/2025/believe-it-or-not)
