# Constitutional Classifiers: Defending against universal jailbreaks

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-03

Anthropic describes input/output classifiers trained on constitutional principles using synthetic data to filter jailbreak prompts. In automated evaluation, unprotected Claude 3.5 Sonnet had an 86% success rate against 10,000 synthetic jailbreak prompts, dropping to 4.4% with the protection; over-refusal increased by only 0.38% (not statistically significant) and compute overhead rose 23.7%. In human red-teaming, 183 participants spent over 3,000 hours over two months without finding a universal jailbreak; in a February 2025 public demo, after 339 participants made over 300,000 conversations, one person found a universal jailbreak and four passed all eight levels.

## Practical use

Shows the design, measured results, and exposed attack techniques (cipher encoding, role-play, keyword substitution, prompt injection) of constitutionally trained classifier-based jailbreak defense, useful for designing LLM safety defenses and red-team evaluation plans.

## Evidence and limitations

Results are based on a specific Claude model version and a self-selected set of jailbreak prompts; the demo environment differed from real attack scenarios (automated graders gave tighter feedback loops and no live protection updates). Anthropic also acknowledges the system cannot block all jailbreaks and must be combined with other defenses.

[Source](https://www.anthropic.com/research/constitutional-classifiers)
