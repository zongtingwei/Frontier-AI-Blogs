# Google DeepMind's Frontier Safety Framework 2.0: Critical Capability Levels and Mitigation Protocols

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/14a48e4ef052fba75b651ea23845c2e9557f5c638e2767656decc6410861aae3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-04

Google DeepMind released Frontier Safety Framework 2.0 on February 4, 2025, a protocol set for severe risks from frontier models. It is built around Critical Capability Levels (CCLs): CCLs are defined for misuse risks in CBRN (chemical, biological, radiological, nuclear), cyberattack, and machine learning R&D — e.g., 'can significantly accelerate AI R&D (roughly 2x relative to 2020–2024 rates)' maps to security level RAND SL 3, while 'can fully automate the AI R&D pipeline at competitive cost' maps to RAND SL 4; two instrumental reasoning levels are defined for deceptive alignment risk, with the first level mitigated by automated monitoring of explicit model reasoning such as chain-of-thought. Mitigations fall into two categories — security mitigations preventing model weight theft, and deployment mitigations (safety fine-tuning, misuse filtering/detection, safety case review processes) — plus early-warning evaluations and alert thresholds, with governance reviewed by bodies such as the AGI Safety Council.

## Practical use

Useful for understanding how a frontier AI lab systematically defines capability thresholds, designs evaluation triggers, and tiers safety mitigations; it offers a concrete reference for comparing lab frameworks (e.g., Anthropic RSP, OpenAI Preparedness), studying safety cases and control evaluations, or drafting corporate AI risk management policies.

## Evidence and limitations

The report states the framework is exploratory and based on early research; whether CCLs correspond to real-world harm is uncertain, and mitigations are only effective with industry-wide adoption, limiting the social value of single-organization adoption. Mitigations for the second instrumental reasoning CCL are still under research, deceptive alignment evaluations rely on assumptions like monitorable chain-of-thought, and the security levels and mitigations are recommended baselines subject to change rather than empirically validated risk quantifications.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf)
