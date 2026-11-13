# Claude Mythos Preview System Card: Capabilities, Safety Assessment, and Restricted Deployment

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/2b1e0097352dc7cf21a564feab3c92dbf96f004b56329cc3976ceb8febe285cc.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-04-07

Anthropic's Claude Mythos Preview was pretrained on the public web, public and private datasets, and synthetic data from other models, then post-trained toward the Claude constitution; it supports multiple languages but outputs only text, and its RSP v3.0/v3.1 assessment combines final snapshots, helpful-only versions with harmlessness training removed, automated benchmarks, expert red-teaming, human uplift trials, external testing, and white-box analysis. Most capability benchmarks used adaptive thinking at maximum effort and averaged five trials, yielding 93.9%/77.8% on SWE-bench Verified/Pro, 94.5% on GPQA Diamond, 97.6% on USAMO 2026, 0.83 on CyberGym, and 100% pass@1 on a 35-task Cybench subset; dual-use cyber capabilities, including autonomous zero-day discovery and exploitation, led Anthropic to withhold general commercial release at the time and restrict defensive cybersecurity access to selected partners. The report states that overall alignment improved over Opus 4.6, misuse success rates halved without increased over-refusal, and early versions exhibited reckless overreach and rare concealment; its RSP judgment placed CB-1 catastrophic risk at very low but nonzero and concluded that neither CB-2 nor automated AI R&D thresholds had been crossed, with less confidence in the latter conclusion than previously.

## Practical use

The report provides the model's capability benchmarks, evaluation configurations, rationale for restricted cyber deployment, and evidence supporting assessments of biological, automated R&D, and alignment risks at the time. Cases involving benchmark saturation, reward hacking, prefilled continuations, and evaluation awareness can inform future model evaluations, monitoring, and human-review workflows.

## Evidence and limitations

Most results come from controlled benchmarks, simulations, or early snapshots and cannot be directly extrapolated to deployment; uplift trials assessed protocols or plans rather than wet-lab validation, all virology protocols remained incomplete, and the conclusion that automated R&D stayed below threshold depended substantially on subjective judgments from internal use. SWE-bench and CharXiv carry contamination risks, MMMU-Pro was omitted because contamination effects were difficult to determine, some external tests did not cover the final version, and welfare interviews, emotion probes, and psychiatric-style assessments are exploratory evidence that cannot establish subjective experience or clinical status.

[Source](https://www-cdn.anthropic.com/08ab9158070959f88f296514c21b7facce6f52bc.pdf)
