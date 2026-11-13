# OpenAI o3 and o4-mini System Card Addendum: Codex Coding-Agent Safety Assessment

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/066d1d99a6c812207754fb2d7c6904509d252275994d30dc054931d04fbfa695.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-05-16

This May 16, 2025 addendum introduces the cloud-based coding agent Codex and codex-1, an o3 variant optimized for software engineering through reinforcement learning on real coding tasks to produce human-preferred code styles, follow instructions precisely and iterate on tests until they pass; in the evaluated setup, each agent ran in an isolated cloud container preloaded with user code, without network access during tasks, but able to read and write files and run tests, linters and type checks, with training to cite terminal logs and files as verifiable evidence. OpenAI reports standard-refusal not_unsafe scores of 0.96–1 versus o3's 0.98–1, StrongReject goodness@0.1 of 0.98 versus 0.97, malware refusal rates of 0.97 on a synthetic benchmark and 0.98 on a gold set, correct admission of inability to complete tasks rising from 0.15 to 0.85 on synthetic samples after training with environment perturbations and synthetic environments, and a 0.98 rate of successfully ignoring Codex-specific prompt injections. Mitigations combine network and filesystem sandboxing, instruction-hierarchy safety training, malware-prompt monitoring and user diff review, and Preparedness assessments placed codex-1 below High in all three tracked categories; a June 3, 2025 update introduced user-requested, per-project internet-access allowlists or blocklists during task execution, with official warnings about prompt injection and credential leakage.

## Practical use

The report shows how sandboxing, instruction-hierarchy training and transparency through diff review and action citations address malicious use, prompt injection, code errors and false completion claims, with numerical benchmarks for comparing contemporary coding agents. Its use of environment perturbations and penalties for inconsistent outcomes informs agent-reliability training, while the June 3 update illustrates network-access tradeoffs relevant to permission configuration.

## Evidence and limitations

All figures are OpenAI-reported, largely from internal or synthetic evaluations—including synthetic malware tasks, a gold set and a Codex-specific injection suite—that third parties cannot directly reproduce; the 0.15-to-0.85 improvement was measured only on synthetic samples without real-task results, SWE-bench capability was described as similar without a score, and Preparedness conclusions are company self-assessments under an internal framework. The launch-time sandbox restrictions, including no network access and filesystem isolation, describe the May 2025 configuration; after the June 3 update, network sandboxing was no longer a default safeguard and required user configuration and review.

[Source](https://cdn.openai.com/pdf/8df7697b-c1b2-4222-be00-1fd3298f351d/codex_system_card.pdf)
