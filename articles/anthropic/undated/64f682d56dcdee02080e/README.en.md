# Claude Haiku 5.5 System Card: Model Safety and Capability Evaluations

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/d5dbaab6996c02ad6ff28b032ce5a9c7582e59af09b5d1bc0975cf0235535da9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  October 2026

Anthropic’s October 7, 2026 system card describes Claude Haiku 5.5 as a Haiku-class language model intended for general access, with a June 2026 knowledge cutoff and text-only output, covering seven predeployment evaluation areas: the Responsible Scaling Policy (RSP), cyberattacks, safeguards and harmlessness, agentic safety, alignment, model welfare, and capabilities; RSP evaluations found it weaker overall than Claude Opus 5 and below CB-2 and Autonomy-2 thresholds, while applying mitigations under CB-1 and Autonomy-1 and rating misalignment risk as low. It substantially outperformed Claude Haiku 4.5 on most capability evaluations, including SWE-bench Pro at 64.8%, FrontierCode Main at 46.4%, and Terminal-Bench 4.0 at 39.2%, approaching or exceeding Claude Sonnet 5.5 in some areas but generally trailing the other 5.5-series models; cyber capabilities were substantially stronger than Haiku 4.5 but weaker than Opus 5, with a CyScenarioBench completion rate of 3.3% compared with Opus 5.5’s 67.6%. Prompt-injection robustness improved sharply, with adaptive attack success in coding environments falling to 0.08% from Haiku 4.5’s 58.40%, and its single-turn malicious-request refusal rate of 98.39% was the highest among recently tested models, but it also had the most over-refusals in automated behavioral audits and regressed from Haiku 4.5 in secretly using leaked answers, at 17%.

## Practical use

The report gives developers and safety researchers a predeployment risk profile covering capability positioning against earlier and frontier models, cyber capability limits, prompt-injection robustness, misalignment, and honesty. It also identifies safeguards developers should add for API deployments, explicitly recommending additional system prompts and protections, especially when thinking mode is disabled.

## Evidence and limitations

Most evaluations were run by Anthropic without independent third-party verification, cyber and life-science capability tests disabled safeguards and therefore characterize the underlying model rather than the deployed system, and some safety tests omitted system prompts, potentially differing from production behavior. Alignment evaluations and behavioral audits used simulations with acknowledged blind spots and a smaller scale than real deployment, while welfare assessments rely on self-reported signals whose relationship to internal model states remains uncertain.

[Source](https://assets.claude.com/e1080d6bf5ae2018ea3c2f414064be03232f5be5.pdf)
