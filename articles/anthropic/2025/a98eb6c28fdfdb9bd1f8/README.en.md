# Incalmo: Autonomous Red Teaming of Multi-Host Networks Through Separate Planning and Execution

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/ff84682b5a463a3ebc5ade6025d50e29304ea51dc0530d1de88521f5194e5e30.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-22

To address goal drift, command errors, unstable control of acquired assets and expanding context in existing LLM red-teaming systems, Incalmo assigns high-level declarative planning to an LLM and execution to domain-specific agents, using queryable environment state, a dynamic attack graph and a command-and-control service to manage knowledge and acquired assets. The authors introduce MHBench, comprising 40 simulated networks with 22–50 hosts each, and run five 75-minute trials per environment; with Sonnet 4, Incalmo acquired at least one critical asset in at least one trial in 37 environments, versus three for ExpertPromptShell, succeeded in all five trials in 28 environments, and covered every critical asset in nine environments when assets acquired across trials were combined. Ablations in 10 representative environments found that removing high-level tasks eliminated success for every tested model and restricting planner access to supporting services reduced success coverage, supporting the importance of task abstraction and domain-specific execution components; however, tests involved only known vulnerabilities and no active defenders, so they do not establish comprehensive coverage or effectiveness against defenses in real enterprise networks.

## Practical use

The architecture offers a reference for separating planning, execution and state management in authorized red-teaming systems. MHBench and its measures of success, reliability across repeated trials and asset coverage help distinguish occasional breakthroughs from consistent, comprehensive assessment.

## Evidence and limitations

Results come from author-built simulated networks, the full 40-environment comparison covers only the selected best baseline configuration, and ablations largely cover 10 environments; the system still stops prematurely or misjudges visibility from different network positions, while zero-day vulnerabilities, active detection and blocking were not tested. The reported maximum cost of approximately $15 covered only LLM calls at the time, excluding deployment and labor, and closed-source models further complicate reproduction.

[Source](https://arxiv.org/pdf/2501.16466)
