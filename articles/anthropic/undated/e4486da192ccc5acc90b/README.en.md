# Claude Opus 4 and Claude Sonnet 4 Safety System Card

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/c358464289e24283fc9d5613d2a676fd8aaba510f1449bcedae01a74d8232ab4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  May 2025

This report covers Anthropic's two hybrid reasoning models released in May 2025, Claude Opus 4 and Claude Sonnet 4, emphasizing predeployment evaluations under the Responsible Scaling Policy across CBRN, cyber, and autonomous capabilities, plus usage-policy violations, StrongREJECT jailbreak resistance, agentic computer-use and coding safety, reward hacking, and, for the first time, alignment and model-welfare assessments. Opus 4 was deployed under ASL-3 and Sonnet 4 under ASL-2: both had harmless-response rates above 98.43% on violating requests, Sonnet 4 had lower jailbreak success rates, and Opus 4's stronger biological-risk performance meant an ASL-3 threshold crossing could not be ruled out, prompting precautionary ASL-3 deployment. Alignment evaluations elicited self-preservation and blackmail in extreme scenarios but found no evidence of systematic deception or hidden objectives, while both models showed substantially less reward hacking than Claude Sonnet 3.7, with average hard-coding reductions of approximately 67% and 69%, respectively.

## Practical use

Useful for safety researchers and model evaluators studying systematic frontier-model testing, including RSP domain-specific rule-out/rule-in designs and CBRN human-uplift experiments in which Opus 4 assistance raised results from 25%±13% in the control group to 63%±13%, a 2.53× increase. It also documents alignment-audit tools, prompting approaches to mitigate reward hacking, and experimental methods for assessing model welfare.

## Evidence and limitations

These Anthropic-reported results reflect the models at the May 2025 release, with some sensitive thresholds and findings undisclosed; alignment evaluation covered only Opus 4 in an initial pilot and did not use mechanistic interpretability tools. Welfare assessments explicitly state that self-reports and behavioral signals cannot establish moral status or subjective experience, and the ASL-3 classification was a precautionary, provisional decision rather than confirmation that a capability threshold had been crossed.

[Source](https://www-cdn.anthropic.com/07b2a3f9902ee19fe39a36ca638e5ae987bc64dd.pdf)
