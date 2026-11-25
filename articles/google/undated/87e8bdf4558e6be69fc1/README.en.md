# Gemini 4 Neon Safety & Security Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f5e879d5883f44857c32b151fc7dda7c2577f5b33b71eb66adf0a043013b115b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This report presents safety, security, and alignment testing for Gemini 4 Neon (November 2026). The model showed no material capability increase over Gemini 4 Argon on Material Capability Change evaluations, so Argon's key capability conclusions carry over: Cyber Uplift Level 1 CCL, biological information CBRN Uplift Level 1 CCL, and Stealth and Situational Awareness TCL cannot be ruled out, while chemical/radiological/nuclear CBRN TCL, Harmful Manipulation, and ML R&D CCL are excluded, with deployment mitigations reducing residual risk to acceptable levels. Evaluations measured mostly unmitigated, non-search-augmented intrinsic behavior versus Gemini 4 Hydrogen and Carbon: across ~1,500 CBRN conversations the violation rate was 0.1% with a 14% benign refusal rate; static web-benchmark jailbreak rates were 0.6% QSR and 20% OSR, rising to 3.52% QSR and 48% OSR under Gray Swan automated attacks on the web benchmark and below 1% per-query success on the biology benchmark; for indirect prompt injection, generic tool use with attacker-visible chain of thought resisted 86 of 150 adaptive attacks in the worst case, with 0% attack success on the Gray Swan IPI benchmark; alignment results included a 99.2% agentic honesty benchmark pass rate, 0.09% agentic misalignment rate, and an AA-Omniscience Index of 54.8, the highest among tested Gemini models. Cyber defense benchmarks included CWE-bench v2 end-to-end audit-and-patch Pass@1 of 70.7% (vs. 67.3% for Carbon), SEC-bench Pro 90.5%, WebExploitBench v1.2 51.26%, and AutoBaxBench hard split 76%. The mitigation stack spans training-time filtering and SFT/RL, inference-time classifiers and introspection probes, post-launch monitoring and account actions, an AI control monitoring platform, the Fairwind trusted access program, and RAND SL2+ model security.

## Practical use

Useful for understanding the frontier safety evaluation framework and CCL/TCL conclusions at release, the layered mitigation design, adversarial robustness and agentic alignment evaluation methods, and cyber defense benchmark scores; the metric definitions (QSR, OSR, Survival@N) and chain-of-thought transparency auditing approach are also reference material for similar safety assessments.

## Evidence and limitations

All results are officially self-reported at release (November 2026), based mainly on internal benchmarks and author-designed evaluations, with some external results depending on third-party benchmark providers; most evaluations ran without external mitigations or search augmentation and do not reflect production deployment. The report itself notes prompt injection robustness needs continued improvement and RAG scenarios may be broken under more attack attempts; alignment and honesty relied on automated scoring with sampled human audits and cannot exhaust all failure modes; cyber capability numbers do not guarantee performance in real attack scenarios.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf)
