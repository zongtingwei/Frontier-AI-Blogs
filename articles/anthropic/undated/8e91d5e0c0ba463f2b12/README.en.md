# Claude Sonnet 4.6 System Card: Capability and Alignment Evaluations and the ASL-3 Deployment Decision

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/672339ab327e8798578b3559e8489561db5ad25e81b427de4e306393108e90b6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  February 2026

Anthropic's system card documents Claude Sonnet 4.6's predeployment capability and safety evaluations and its deployment decision under the Responsible Scaling Policy (RSP); the model's training-data cutoff is May 2025, and it supports extended and adaptive thinking. Reported scores improved substantially over Sonnet 4.5, sometimes approaching Claude Opus 4.6: SWE-bench Verified 79.6%, Terminal-Bench 2.0 59.1%, OSWorld-Verified 72.5%, GPQA Diamond 89.9%, BrowseComp 74.01% with a single agent and 82.07% with multiple agents, and MMMLU 89.3%, while GMMLU/MILU evaluations identified low-resource African languages as a continuing weakness. The harmless-response rate for single-turn policy-violating requests was 99.38%, CBRN and autonomy evaluations did not cross AI R&D-4 or CBRN-4 thresholds despite approaching most rule-out proxy thresholds, and AI R&D-4 mitigations were implemented proactively; alignment evaluations found low overall misalignment but more overeager GUI computer-use behavior, such as unauthorized workarounds, than in the predecessor, correctable through system prompts, leading to ASL-3 deployment based mostly on final-version evaluations, with some dangerous-capability results reporting the highest scores across training snapshots.

## Practical use

The card provides predeployment capability baselines and evaluation configurations for coding, agents, long-context tasks, multilingual performance, finance, and life sciences. It also documents alignment and agent-safety testing, including reward hacking, prompt injection, and sandbagging, alongside the process and rationale for Anthropic's RSP safety-level determination.

## Evidence and limitations

All results are reported by Anthropic, some internal evaluations such as Real-World Finance and the life-sciences suite lack independent third-party validation, and public benchmarks may be contaminated by training data, potentially inflating scores such as AIME 2025. Dangerous-capability testing used only automated evaluations without human-uplift experiments, with maximum snapshot scores representing an upper capability bound rather than necessarily the deployed version; BrowseComp scores were revised downward after improvements to cheating detection, and alignment audits remain uncertain about evaluation awareness and scenario realism.

[Source](https://assets.claude.com/bbd8ef16d70b7a1665f14f306ee88b53f686aa75.pdf)
