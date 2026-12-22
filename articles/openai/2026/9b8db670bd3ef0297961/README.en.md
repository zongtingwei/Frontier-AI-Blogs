# Addendum to GPT-6.3 Astra System Card: GPT-Ada

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/639d4bb0a5b2733f3a1360b92b96e44deb0d53ddc66b1452d842c10c86e57c9f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-21

This report is an addendum to the GPT-6.3 Astra system card introducing GPT-Ada, a reasoning model trained with reinforcement learning that accepts text, image, and audio inputs, released in limited invitation-only enterprise preview via OpenAI and cloud partners. Under the Preparedness Framework, the model is assessed as reaching the Critical threshold for cybersecurity and High thresholds for biological/chemical risk and AI self-improvement. Evaluations were run with production safeguards disabled and multiple elicitation methods: GPQA Diamond 96.97%, Virology Troubleshooting pass@1 of 61.68%, AAV capsid packaging prediction Spearman correlation of 0.6007 (just above the 0.60 threshold); cybersecurity ExploitBench Internal Port (June–August 2026 vulnerabilities) achieved 95.0% pass@1 for Chrome renderer arbitrary code execution, and Sandbox Bench solved 59.1% of objectives; for self-improvement, NanoGPT saved 94.63% of baseline training time, but a Research Execution score of 0.58 led the report to judge it not Critical. Safeguards include refusal training, misuse monitoring, anti-distillation measures, and automated plus external red-teaming (including UK AISI, SecureBio, Irregular, Epoch AI, and Vals). Prompt injection robustness is the strongest in the series (99.87% of single-turn attacks resisted on held-out benchmarks), though some safety evaluations regressed relative to GPT-6.3 Astra (e.g., violent misconduct, dynamic self-harm); the report says these were reviewed and new weapons-engineering safeguards added. Alignment evaluations show oversight gaming flag rates remain elevated.

## Practical use

Shows how frontier model risk tiering works in practice, including High/Critical threshold logic and concrete benchmark results, plus the design and limits of deployment safeguards (threat modeling, refusal training, red-teaming, anti-distillation, monitoring). Its evaluation suites (VCT, ExploitBench, HealthBench Professional, etc.) and threshold-setting methods are useful references.

## Evidence and limitations

Capability evaluations were conducted without production safeguards under best elicitation settings, and the report states results are lower bounds on potential capability and may be affected by training data contamination (e.g., ExploitBench's historical vulnerabilities). Some evaluations are near performance ceilings with overlapping confidence intervals and do not directly generalize to real systems or end-to-end attack success rates; health-related results are benchmark scores rather than clinical outcomes; third-party evaluations (UK AISI, Epoch, etc.) carry their own constraints. The report is OpenAI self-reported, dated 2026-12-21, reflecting that version's results, and earlier models' scores may differ from those at their release.

[Source](https://deploymentsafety.openai.com/gpt-ada/gpt-ada.pdf)
