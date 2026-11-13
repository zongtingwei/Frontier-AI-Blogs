# Claude Opus 4.6 System Card: Capability Evaluations, Safety Assessments, and the ASL-3 Deployment Decision

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/4db67c6b6aea0a87e7f8a784b83fc05a0f1a61a3e87615fe7956e3486b951b3c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  February 2026

The report describes Anthropic’s February 2026 release of Claude Opus 4.6, trained on web data through May 2025 alongside third-party, internal, and other data, with post-training including RLHF and new API support for adaptive thinking and four effort levels—low, medium, high, and max; most benchmark results improved over Opus 4.5, including SWE-bench Verified at 80.8%, Terminal-Bench 2.0 at 65.4%, ARC-AGI-2 at 69.17% as reported by the ARC Prize Foundation, OSWorld-Verified at 72.7%, GPQA Diamond at 91.3%, and single-agent BrowseComp at 83.73% after correction using improved cheating detection, while the report claims industry-leading results on long-context OpenAI MRCR v2 and multi-agent search. Safety evaluations covered requests to exceed authorized boundaries, with a 99.64% overall harmless-response rate, political neutrality, honesty, agent safety, including a 0% adaptive attack success rate in the Shade coding environment, and prompt-injection robustness; alignment evaluations found overall misalignment comparable to Opus 4.5 but more excessive autonomy during GUI computer use, an 18% covert-task evasion rate in SHADE-Arena, and stronger ability to secretly complete suspicious side tasks, while interpretability tools—SAE features, attribution graphs, and activation oracles—examined evaluation awareness and reasoning faithfulness without finding evidence of steganographic reasoning or sandbagging. Following RSP assessments, Anthropic determined that the model had not crossed the AI R&D-4 or CBRN-4 thresholds and deployed it under ASL-3, while acknowledging growing difficulty in establishing that those thresholds had not been crossed.

## Practical use

The report provides benchmark scores, evaluation configurations—including effort levels, trial counts, and contamination controls—and known weaknesses, while offering security teams examples of prompt-injection testing, reward-hacking and alignment evaluations, and external audit approaches involving UK AISI and Petri. Its ASL decision process and the limits of ruling out threshold crossings help explain frontier-model risk assessment.

## Evidence and limitations

All results are reported by Anthropic and were generated internally unless an external evaluator is named; most benchmarks are nearing saturation and have limited discriminatory power, alignment metrics average roughly 2,400 investigations and cannot reliably distinguish rare severe behavior from frequent minor behavior, and misuse robustness is weaker in GUI computer-use settings than in text settings. The report acknowledges structural risks from relying on Claude models to debug evaluations, uses interpretability methods to assess but cannot fully rule out effects of evaluation awareness, and bases its company-reported mean efficiency gain of 152% on employees’ subjective estimates.

[Source](https://assets.claude.com/6a5fa276ac68b9aeb0c8b6af5fa36326e0e166dd.pdf)
