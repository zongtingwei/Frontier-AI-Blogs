# Redeploying Fable 5: Export Controls Lifted and a Jailbreak Severity Rating Framework

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-30

On June 12, 2026, the US government imposed export controls on Claude Fable 5 and Mythos 5 in response to a jailbreak method reported by an Amazon researcher, and Anthropic suspended all access; the controls were lifted on June 30, Fable 5 reopened globally on July 1, and Mythos 5 remained restricted to approved US institutions. Anthropic confirmed the jailbreak only reached low-risk defensive tasks within the safety classifier's margin, and trained a new classifier that blocks the technique in over 99% of cases. The post also describes the safety-margin approach for the cyber attack surface, a four-dimensional jailbreak severity rating framework drafted with Amazon, Microsoft, Google and others (capability uplift, breadth of uplift, weaponization difficulty, discoverability), and four security cooperation commitments to the US government.

## Practical use

Useful for understanding how frontier model deployments proceed under government export controls, the safety-margin design principle for safety classifiers, and the jailbreak severity rating framework and HackerOne submission channel being discussed—directly relevant to AI safety governance and enterprise compliance research.

## Evidence and limitations

The post is Anthropic's official account; the new classifier's blocking rate and government endorsement are company-reported, and CAISI testing details are not public. The rating framework is still in draft and may evolve; model availability and access described reflect the post's time and should be checked against official announcements.

[Source](https://www.anthropic.com/news/redeploying-fable-5)
