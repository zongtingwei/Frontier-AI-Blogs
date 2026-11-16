# Lessons from implementing Anthropic’s Responsible Scaling Policy (RSP)

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-20

Anthropic reflects on implementing its first Responsible Scaling Policy, aimed at preventing catastrophic safety failures and misuse of frontier models. It outlines five high-level commitments: defining and publishing “red-line capabilities,” assessing frontier risks, establishing ASL-3 security standards and pausing training or deployment when necessary, iterating on the policy, and establishing safeguards. The post also reviews threat modeling, the strengths and weaknesses of evaluation methods—question-and-answer datasets, human trials, automated task evaluations, and expert red teaming—protections against model-weight theft, and internal oversight structures, while announcing that an updated RSP is being developed.

## Practical use

The post illustrates how a frontier AI lab puts high-risk safety management into practice, including the rationale behind red-line capabilities and ASL levels, and the uses and limitations of different capability evaluation methods. Multiparty authorization and time-limited access to prevent insider theft, alongside safeguards such as independent audits and anonymous employee reporting, offer reference points for designing AI safety governance processes.

## Evidence and limitations

This is Anthropic’s interim account of its own policy, whose effectiveness has not been independently verified; experts reasonably disagree about priorities for risks such as CBRN, threat models remain incomplete, and elicitation cannot guarantee that every dangerous capability will be uncovered. Published before the AI Seoul Summit, the post describes ASL-3 standards that were still under development and does not provide detailed controls or their eventual effectiveness.

[Source](https://www.anthropic.com/news/reflections-on-our-responsible-scaling-policy)
