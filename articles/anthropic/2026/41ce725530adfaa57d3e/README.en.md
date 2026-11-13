# Next-generation Constitutional Classifiers: More efficient protection against universal jailbreaks

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-09

Anthropic introduces Constitutional Classifiers++: a low-cost internal activation probe first screens all traffic, then suspicious conversations are escalated to a probe-classifier ensemble that judges risk using both inputs and outputs. Per Anthropic's report, over one month of deployment on Claude Sonnet 4.5 the false refusal rate for benign requests was 0.05%, and the estimated compute overhead when applied to Opus 4.0 traffic was around 1%. Over 1,700 hours and 198,000 red-team attempts found one high-severity vulnerability; at that time no universal jailbreak had been found.

## Practical use

Offers a cost-optimized architecture for safety systems: using internal signals for initial screening, joint contextual judgment, and tiered escalation, while tracking both attack success rate and false refusals of benign requests.

## Evidence and limitations

Results come from Anthropic's own tests and specific deployment traffic; the refusal rate and compute overhead correspond to different models and statistical conditions. The absence of a found universal jailbreak does not mean no vulnerabilities exist, nor does it guarantee protection against future attacks.

[Source](https://www.anthropic.com/research/next-generation-constitutional-classifiers)
