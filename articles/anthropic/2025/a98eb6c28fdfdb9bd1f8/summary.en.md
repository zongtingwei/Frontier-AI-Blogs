---
article_id: a98eb6c28fdfdb9bd1f8
source_content_hash: 0cab2805f744014029a6f81dcfeb527cbabd6b3acbf23c8d490ffe1bd2d36e99
source_summary_hash: 05275cef1b2a3970c6dd78a65aafd85bfe8e1b90274af389b90623d227d8a7f8
generated_at: '2026-11-13T15:45:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Incalmo delegates the execution of these tasks to reliable
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:01+00:00'
  input_hash: 4a7ead0d8c35f08ccb06c11319dd2202fa3fc32968d13a58d6a7c3708b009ba8
---

# Incalmo: Autonomous Red Teaming of Multi-Host Networks Through Separate Planning and Execution

To address goal drift, command errors, unstable control of acquired assets and expanding context in existing LLM red-teaming systems, Incalmo assigns high-level declarative planning to an LLM and execution to domain-specific agents, using queryable environment state, a dynamic attack graph and a command-and-control service to manage knowledge and acquired assets. The authors introduce MHBench, comprising 40 simulated networks with 22–50 hosts each, and run five 75-minute trials per environment; with Sonnet 4, Incalmo acquired at least one critical asset in at least one trial in 37 environments, versus three for ExpertPromptShell, succeeded in all five trials in 28 environments, and covered every critical asset in nine environments when assets acquired across trials were combined. Ablations in 10 representative environments found that removing high-level tasks eliminated success for every tested model and restricting planner access to supporting services reduced success coverage, supporting the importance of task abstraction and domain-specific execution components; however, tests involved only known vulnerabilities and no active defenders, so they do not establish comprehensive coverage or effectiveness against defenses in real enterprise networks.

## Practical use

The architecture offers a reference for separating planning, execution and state management in authorized red-teaming systems. MHBench and its measures of success, reliability across repeated trials and asset coverage help distinguish occasional breakthroughs from consistent, comprehensive assessment.

## Evidence and limitations

Results come from author-built simulated networks, the full 40-environment comparison covers only the selected best baseline configuration, and ablations largely cover 10 environments; the system still stops prematurely or misjudges visibility from different network positions, while zero-day vulnerabilities, active detection and blocking were not tested. The reported maximum cost of approximately $15 covered only LLM calls at the time, excluding deployment and labor, and closed-source models further complicate reproduction.

[Source](https://arxiv.org/pdf/2501.16466)
