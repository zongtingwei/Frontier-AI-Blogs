# Anthropic's Summer 2025 Pilot Sabotage Risk Report

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/e88a248bd0686544a7bf5a1439110bef87c1bff65c5e4a66d2da1ac8d19ea529.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-26

Anthropic's report assesses the sabotage risk of Claude Opus 4 causing catastrophic outcomes via misaligned behavior, concluding the risk is very low but not negligible; since Opus 4 did not cross the ASL-4 AI R&D capability threshold, the report was not load-bearing under the RSP at the time. The argument rests on three claims: Opus 4 is unreliable on long-horizon agentic tasks, cannot reliably hide its reasoning or cover its tracks even when prompted to, and is unlikely to hold dangerous goals stable across interactions. Evidence includes SHADE-Arena evaluations (0% escape success with extended thinking enabled and monitoring, 26% with a hidden scratchpad), sandbagging evaluations, Subversion Strategy evaluations (0% win rate in large setups), pre-deployment alignment audits, and internal Claude Code monitoring (an LLM monitor achieving 50% recall at roughly 0.1% false positive rate on internal traffic). The report then analyzes nine catastrophe pathways, such as targeted sabotage of safety R&D, code backdoors, training data poisoning, self-exfiltration, and sabotage of government decision-making, listing the strength of mitigating factors for each. It was reviewed by Anthropic's internal Stress-Testing team and external METR, with the public version redacted.

## Practical use

Shows how a frontier lab builds a systematic safety case from capability evaluations, alignment audits, and monitoring measures, and offers a framework for analyzing nine catastrophe pathways with applicability-failure condition lists, useful for designing model safety evaluations and monitoring systems.

## Evidence and limitations

Evidence is current as of August 20, 2025 with finalization on October 26, 2025, so it may not apply to later models; it explicitly excludes threat models involving deliberate human involvement, has limited confidence in capability elicitation, lacks mechanistic interpretability support, and gives no precise probability estimates. Opus 4.1 was judged covered, but Sonnet 4.5 and Haiku 4.5 were not; the threat-pathway analysis focuses on Anthropic internal and government deployment scenarios.

[Source](https://alignment.anthropic.com/2025/sabotage-risk-report/2025_pilot_risk_report.pdf)
