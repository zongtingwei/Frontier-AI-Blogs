# Circuits Updates - April 2025

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This update uses attribution graphs to analyze a failed jailbreak of Haiku, finding the model also refuses benign detection questions with similar spelling; intervention experiments support an explanation in which refusal openers and topic jointly drive subsequent erroneous wording, but the root cause of the initial refusal was not found. The article also shows how overly narrow data distributions can mislead feature naming, reports that six of the ten most densely activating CLT features have plausible explanations, and offers advice on skill-building for mechanistic interpretability research.

## Practical use

Provides an exemplar of interpretability experiments moving from graph-structure hypotheses to testing via input variants and interventions, and reminds researchers to validate feature labels with diverse data.

## Evidence and limitations

The content is preliminary research; error nodes in attribution graphs hinder root-cause explanation, and the claim that the model saw similar jailbreaks in training remains speculation. Semantic explanations of dense features are uncertain, and CLT geometric conclusions cannot be directly applied to SAEs.

[Source](https://transformer-circuits.pub/2025/april-update/index.html)
