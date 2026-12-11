# Anthropic Updates Alignment and AI R&D Risk Assessments from August Risk Report

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

Anthropic has released two updates to its August 2026 risk report. Misalignment risk is still rated "low" but has risen since August because a new internal model (called Model 7 in the update) is more capable and harder to evaluate—not due to any internal incident—and the assessment partly relies on subjective judgment. Automated AI R&D risk moved from "low" to "uncertain", mainly because safeguards are insufficient to stop the most sophisticated attackers from stealing model weights, and there are now cases of models completing production-usable improvements end to end, though R&D is not fully automated. Mitigations include delaying the next frontier model pretraining run to January, a 14-day waiting period before using new frontier models for capability research, expanded risk evaluation processes, a high-security compute cluster to protect model weights, and cleanup of RL environments and pretraining data.

## Practical use

Useful for understanding Anthropic's latest self-assessment criteria and rating rationale for catastrophic frontier model risk, and its concrete practices on controlling capability pace, model weight security, and risk evaluation processes—a reference for corporate risk disclosure frameworks.

## Evidence and limitations

The risk ratings are company self-reported and partly rely on subjective judgment, not external audits; the 14-day waiting period does not cover the models in this report and may be revised. The report itself states that no frontier model developer's safeguards can yet stop the most sophisticated threat actors.

[Source](https://www.anthropic.com/news/risk-report-updates)
