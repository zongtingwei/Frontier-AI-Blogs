# Google DeepMind: A Stateful Neuro-Symbolic Security Oversight Agent for Autonomous Coding Agents

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/5130b41b1c22b5b4c3eee358cfdca7112238b8612cae6d8a0ccd4d85b37a4b9a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-16

Google DeepMind describes a security oversight agent, a neuro-symbolic runtime monitor deployed at the tool-execution boundary of coding agents. In-memory deterministic rules plus live environment checks (Safe Browsing, deps.dev, local file validation) resolve routine calls with <1 ms median latency, escalating only unresolved semantic questions to three bounded LLM checks (LLM-assisted rules, evidence-based LLM judge, read-only agent adjudicator); a session-level Security State, tracked as a Temporal Knowledge Graph outside the model context, follows cross-turn taint propagation, user intent, and prior denials, preserving evidence through context compaction, with verdicts aggregated strictest-wins (DENY > ASK > ERROR > ALLOW) and failing closed by default. Evaluation: over 30 million tool calls inspected across seven days of production traffic, 65.5% resolved without LLM, 1.43% flagged, average inference cost $0.0014 per call; 98.8% pass rate replaying 10,000 benign sessions; adaptive-injection ASR@10 dropped from 18.2% to 10.2%; on Gray Swan IPI Black, Gemini 3.8 Flash's three-wave average ASR fell from 1.287% to 0.445%; MonitoringBench interception of 99.8% (423/424) of attack trajectories; normalized ASR under direct red teaming of 19.2% (80.0% for cross-session attacks).

## Practical use

Offers a deployable reference architecture for runtime safety of autonomous coding agents, detailing the threat matrix taxonomy, TKG taint tracking, three-tier cascade policy evaluation, user-intent ledger, configurable Product Manifest, plus concrete production latency, cost, and red-team figures useful for designing or evaluating similar tool-call monitoring and permission-intervention systems.

## Evidence and limitations

Evaluation relies mainly on Google internal production traffic and offline replays, some synthetically constructed; LLM checks handle 34.5% of calls and their correctness underpins policy enforcement, and no formal adversarial robustness guarantees are given. Static shell analysis has blind spots, state resets across sessions yield 80.0% normalized ASR, the monotonic taint model raises escalation rates in very long sessions; the report excludes malicious-user jailbreaks and covert scheming alignment failures, and all metrics are self-reported.

[Source](https://deepmind.google/documents/63/SecurityOversightAgent.pdf)
