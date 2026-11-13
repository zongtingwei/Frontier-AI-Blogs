# Claude Haiku 4.5 System Card: Safety Evaluation of a Small Hybrid Reasoning Model

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/1b9ae5f4f66a65c1b37a031179af3dba35959471a3a5d195e4fe700b87558141.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  October 2025

The report introduces Claude Haiku 4.5, a small, fast hybrid reasoning model released by Anthropic in October 2025, supporting extended thinking and context-aware training with a 200K-token context window; training used public web information through February 2025, third-party data, annotation services, opted-in user data, and internally generated data, followed by post-training methods including RLHF and RLAIF. The supplied summary reports a 99.38% harmful-response rate on single-turn violating requests and a 0.02% benign-request over-refusal rate versus Haiku 3.5's 4.26%; multi-turn failure rates fell to 5% or less across risk categories from a previous maximum of 25%, substantial political-bias asymmetry fell from 38.7% to 5.3%, refusal of malicious Claude Code requests reached 99.17% after mitigation, and computer-use prompt-injection protection reached 92.4% with a classifier. Alignment audits were comparable to or stronger than Claude Sonnet 4.5, although evaluation awareness in approximately 9% of scenarios weakened confidence in some conclusions; reward hacking was roughly halved relative to Haiku 3.5 and broadly matched Sonnet 4.5, with a slightly greater hard-coding tendency, while CBRN and autonomy evaluations remained below ASL-3 thresholds, including 36.6% on the SWE-bench Verified difficult subset, leading to ASL-2 deployment under the RSP.

## Practical use

Provides safety-evaluation methods and quantitative baselines for small models, supporting comparisons with Haiku 3.5, Sonnet 4.5, and Opus 4.1 on harmlessness, prompt injection, reward hacking, CBRN, and autonomy risks. It also illustrates how evaluation awareness can undermine confidence in safety audits.

## Evidence and limitations

All results are self-reported by Anthropic, with alignment and welfare assessments relying on automated workflows using Claude Sonnet 4.5 as auditor and grader; evaluation awareness affects behavioral-audit conclusions, agentic misalignment suite results were withheld as unreliable, and reasoning faithfulness lacks a dependable measure. No human-uplift trials, expert red-teaming, or governmental third-party evaluations were conducted, and this release-time report does not establish the model's current state.

[Source](https://www-cdn.anthropic.com/7aad69bf12627d42234e01ee7c36305dc2f6a970.pdf)
