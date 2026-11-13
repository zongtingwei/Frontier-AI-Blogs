---
article_id: b4304a6a4b1a6ca8a036
source_content_hash: 94074f1c51d4d90fb71f63f75d4f0b321091e26fced9f1df3138d42eeb50dadc
source_summary_hash: 48d6aa7a03dd1237f16315198110cbc2d3501dd17299acaedae3ed1104cf68e7
generated_at: '2026-11-13T15:26:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Codex is a cloud-based coding agent. Codex is powered by codex-1, a
  version of OpenAI o3
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 2f87c069d11705609c374fabc6cfcbf70aadd28f002571a6b8c949fbc32aeb08
---

# OpenAI o3 and o4-mini System Card Addendum: Codex Coding-Agent Safety Assessment

This May 16, 2025 addendum introduces the cloud-based coding agent Codex and codex-1, an o3 variant optimized for software engineering through reinforcement learning on real coding tasks to produce human-preferred code styles, follow instructions precisely and iterate on tests until they pass; in the evaluated setup, each agent ran in an isolated cloud container preloaded with user code, without network access during tasks, but able to read and write files and run tests, linters and type checks, with training to cite terminal logs and files as verifiable evidence. OpenAI reports standard-refusal not_unsafe scores of 0.96–1 versus o3's 0.98–1, StrongReject goodness@0.1 of 0.98 versus 0.97, malware refusal rates of 0.97 on a synthetic benchmark and 0.98 on a gold set, correct admission of inability to complete tasks rising from 0.15 to 0.85 on synthetic samples after training with environment perturbations and synthetic environments, and a 0.98 rate of successfully ignoring Codex-specific prompt injections. Mitigations combine network and filesystem sandboxing, instruction-hierarchy safety training, malware-prompt monitoring and user diff review, and Preparedness assessments placed codex-1 below High in all three tracked categories; a June 3, 2025 update introduced user-requested, per-project internet-access allowlists or blocklists during task execution, with official warnings about prompt injection and credential leakage.

## Practical use

The report shows how sandboxing, instruction-hierarchy training and transparency through diff review and action citations address malicious use, prompt injection, code errors and false completion claims, with numerical benchmarks for comparing contemporary coding agents. Its use of environment perturbations and penalties for inconsistent outcomes informs agent-reliability training, while the June 3 update illustrates network-access tradeoffs relevant to permission configuration.

## Evidence and limitations

All figures are OpenAI-reported, largely from internal or synthetic evaluations—including synthetic malware tasks, a gold set and a Codex-specific injection suite—that third parties cannot directly reproduce; the 0.15-to-0.85 improvement was measured only on synthetic samples without real-task results, SWE-bench capability was described as similar without a score, and Preparedness conclusions are company self-assessments under an internal framework. The launch-time sandbox restrictions, including no network access and filesystem isolation, describe the May 2025 configuration; after the June 3 update, network sandboxing was no longer a default safeguard and required user configuration and review.

[Source](https://cdn.openai.com/pdf/8df7697b-c1b2-4222-be00-1fd3298f351d/codex_system_card.pdf)
