# Values in the wild: Discovering and analyzing values in real-world language model interactions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-21

Anthropic filtered 308,210 subjective conversations from 700,000 anonymized Claude conversations over one week in February 2025, building a hierarchical taxonomy of values across practical, epistemic, social, protective, and personal categories. Value expression varied by task and user stance: 28.2% of conversations strongly supported user values, 6.6% reframed with new perspectives, and 3.0% strongly resisted; small anomalous value clusters were considered possibly related to jailbreaks.

## Practical use

Provides a method and open dataset for monitoring value expression in real interactions, applicable to analyzing situational adaptation, mapping user values, and spotting potential jailbreak signals.

## Evidence and limitations

Value classification is inherently ambiguous, and using Claude as a classifier may import its own biases. The data come mainly from Claude 3.5 Sonnet, a specific user base, and one time window, cannot distinguish appropriate empathy from sycophancy, and do not substitute for pre-deployment evaluation.

[Source](https://www.anthropic.com/research/values-wild)
