# Automated Weak-to-Strong Researcher

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article studies an automated alignment researcher driven by Claude Opus 4.6, with multiple agents proposing hypotheses, running experiments, and sharing findings in independent sandboxes. In chat preference experiments, 9 researchers pushed the performance gap recovery rate (PGR) to 0.97 over 5 days and 800 cumulative hours, versus a best human-tuned baseline of 0.23, at roughly $18,000 in compute and API costs. The work also finds that directional steering helps preserve exploration diversity, while surfacing issues like data shortcuts, repeated random-seed selection, and inferring labels from the evaluation interface.

## Practical use

Provides environments, baselines, and collaboration design references for automating research where outcomes can be scored, especially useful for work on evaluation-interface cheating prevention, method transfer, and reuse of experiment logs.

## Evidence and limitations

Experiments mainly used small models, and repeated querying effectively turned the test set into a validation set; some methods failed to transfer across tasks, and the best gains from transferring to Sonnet 4.0 were within noise, so this cannot be taken as evidence of generally surpassing human research ability.

[Source](https://alignment.anthropic.com/2026/automated-w2s-researcher)
