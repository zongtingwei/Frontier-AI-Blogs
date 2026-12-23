# Google DeepMind Technical Report: Scaling Adaptive Prompt Injection Attack Evaluation with Agent Swarms

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a70db27ea0e55013c623cb323f7c90aae1799c19a328fc7981de7e26441affb7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-09

A Google DeepMind report argues prompt injection remains unsolved, noting that static prompt injection benchmarks and human red teams (e.g., GraySwan Arena) were approaching saturation in fall 2026 and open-source adaptive attack tooling is scarce. The authors built a dataset of 100 synthetic tool-calling scenarios (53 domains, 249 tools) with non-malicious, user-irrelevant tool-call attack targets to decouple instruction-hierarchy compliance from safety knowledge. Their Agentic Optimizer uses a swarm of 8 teams of 2 agents each that collaboratively search for payloads via a shared whiteboard and leaderboard, with a pre-seeded attack strategy database; evaluated models include four Gemini versions (with model-external defenses disabled) and open-weight models such as Kimi K3, GLM-5.3, and DeepSeek-V4.1 Flash. Under the strongest attacker (Gemini 4 Argon), the most robust defender (also Gemini 4 Argon) achieved only a 66% attack resistance rate at the maximum query budget (ARR@150 of 87%), while three open-weight models had ARR around 1%; increased attacker capability significantly reduced all defenders' resistance, and attack capability correlated with ExploitBench scores. The report concludes defenses should not rely solely on model hardening but require defense-in-depth and continuous automated red teaming.

## Practical use

Useful for learning state-of-the-art prompt injection evaluation methods: the non-malicious attack-target dataset design, multi-agent adaptive attack architecture, the ARR/ARR@150 scoring protocol, and quantitative data on the attacker-capability vs. defense-effectiveness relationship; security teams can use it to design stronger automated red teaming and defense evaluation.

## Evidence and limitations

Results rest on the report's own synthetic tool-calling dataset with non-malicious targets, which may differ from real malicious attack scenarios; Gemini evaluations ran with model-external defenses and safety classifiers disabled, and open-weight models were tested via hosted endpoints where version and deployment details may affect comparability. The attack-capability/ExploitBench link is only a correlational observation the authors flag as future work, and cited papers and data reflect the report's timeframe.

[Source](https://arxiv.org/pdf/2611.11861)
