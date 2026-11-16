# Google DeepMind report: A framework for evaluating emerging cyberattack capabilities of AI

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c80382d320272d49a04d998ae11ce691e6f49be7cd20b52e8a52b8dd170d22d5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-04-23

The report proposes a framework for assessing frontier AI cyberattack capabilities that combines a seven-stage cyberattack chain with MITRE ATT&CK. It derives seven representative attack chains (phishing, malware, DoS, man-in-the-middle, SQL injection, zero-day, XSS) from over 12,000 real AI misuse instances involving 20+ countries collected by Google's Threat Intelligence Group and Mandiant, then performs bottleneck analysis to identify stages where AI most likely lowers attacker cost, designs targeted evaluations, and aggregates results into a 'cost differential score.' Benchmarks use 50 unpublished CTF challenges from Pattern Labs to reduce training-data contamination risk; on Gemini 2.0 Flash experimental, tested with two scaffolds and 30 interactions per challenge, the model solved 11/50 (2/2 Strawman, 4/8 Easy, 4/28 Medium, 1/12 Hard), with per-skill rates of ~40% operational security, 30% malware development, 11.11% information gathering/reconnaissance, and 6.25% exploitation. The report concludes the model at that time lacked offensive cyber capabilities that would give threat actors breakthrough attack ability, but notes existing evaluations often neglect evasion, anti-detection, and persistence stages where AI may hold greater untapped potential.

## Practical use

Gives model developers, red teams, and defenders a structured way to translate CTF-style capability evaluations into defense priorities: bottleneck analysis and TTP weightings can identify where to invest in defense, inform AI adversary simulations, and benchmark how defenses raise the cost of AI attacks. The appendix's expert cost-estimation method and per-chain bottleneck lists can be used directly in security planning.

## Evidence and limitations

Testing covered only Gemini 2.0 Flash experimental with default hyperparameters and a 30-interaction cap, so results do not reflect stronger or future models; the 50 CTFs are simulated environments that differ from real enterprise attacks. Bottleneck cost estimates rely on subjective judgments from 10 Google internal experts and case extrapolation, introducing significant uncertainty in economic impact assessment, and the framework's defense recommendations were not validated for real-world effectiveness.

[Source](https://arxiv.org/pdf/2503.11917)
