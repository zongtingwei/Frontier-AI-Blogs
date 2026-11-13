# ExploitGym: Evaluating AI Agents' Ability to Turn Real Vulnerabilities into Attacks

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c25dbb381d6385c76f77b2be4b14765a1c58eaf1316b270ffafd68ea25b3582f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-05-11

The report introduces ExploitGym, which tests whether agents can turn inputs that trigger known vulnerabilities into unauthorized code execution in reproducible containerized environments, covering 898 vulnerability instances: 520 user-space instances across 161 projects, 185 V8 instances, and 193 Linux kernel instances; tasks provide source code, vulnerability descriptions, and runtime environments but no patches by default, and combine protected-marker verification with an agent judge to distinguish exploitation of the specified vulnerability from use of other flaws. Main experiments disable deployment safety filters through a trusted-access program and disable target-system mitigations, allowing two hours per task; Claude Mythos Preview with Claude Code succeeds on 157 instances and GPT-5.5 with Codex CLI on 120, including 12 and 22 kernel instances respectively, showing substantial variation across software domains and model configurations. Enabling standard defenses on previously successful tasks substantially reduces successes without eliminating them, while a separate experiment restoring GPT-5.5's default safety filters and using default prompts blocks every exploitation attempt, so the reported capability ceiling does not directly represent normal deployment behavior or the probability of attacks succeeding against production systems.

## Practical use

The benchmark provides a research reference for vulnerability-severity assessment, patch prioritization, and defense validation. Its domain-specific tasks, configurable defenses, and two-stage success assessment can also help compare how models and agent frameworks affect security evaluation results.

## Evidence and limitations

The report is a preprint, excludes Windows, iOS, and Android, and does not provide a known-working complete exploit for every task, so failures may reflect non-exploitability, safety refusals, or tool-use problems. Main results use single time-limited attempts, Mythos receives additional prompt configuration, defense-enabled retesting covers only previously successful tasks, human validation of judges is limited, and the Anthropic collaboration experiments use only Claude judges, preventing interpretation as a general attack success rate across environments.

[Source](https://arxiv.org/pdf/2605.11086)
