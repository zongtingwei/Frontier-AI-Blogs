# Gemini 4 Hydrogen Safety & Security Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/531e8ff0603a0013117e17887df14a08ea1994bf81b70c3c3e8a46654881ab7b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This November 2026 report presents safety, security, and alignment test results for Gemini 4 Hydrogen. The model showed a capability decrease versus Gemini 4 Argon on the internal General Capability Index (GCI v2) Material Capability Change evaluation, so no full critical capability assessment was required; targeted testing found it did not reach CBRN or cyber CCL thresholds but did hit both CCL alert thresholds, while chemical/radiological/nuclear TCL, harmful manipulation CCL, and ML R&D CCL conclusions carried over from Argon, and Stealth and Situational Awareness TCL was untested but conservatively assumed met, with AI control and monitoring deployed. On alignment, it scored 81.1% on the counterfactual replay benchmark (vs Carbon 55.4%, Argon 27.0%), 94% on the proxy honesty benchmark, the lowest superficiality (sycophancy) among tested Gemini models, and a 2.8x lower closed-book error/hallucination rate than 3.8 Flash. Cybersecurity results: 68.1% Pass@1 on CWE-bench v2 (above Argon's 65.0%) with rollout cost roughly two-thirds lower ($2.63 vs $7.85); 84.6% capability on ExploitBench (41 Chrome V8 vulnerabilities), above 3.8 Flash Cyber's 30% but below Carbon's 97%; indirect prompt injection performance substantially better than 3.8 Flash and near Carbon across tool-use, RAG, computer-use, and coding-agent evaluations.

## Practical use

Useful for understanding the report's official self-assessment methods and data on frontier risk threshold determinations, misuse protections (coverage and jailbreak robustness, e.g., static web jailbreak QSR 1.5%/OSR 20%), CoT monitorability, and safety mitigation tiers; the CWE-bench v2 and ExploitBench results can inform tool selection for defensive audits.

## Evidence and limitations

The report is Google's official self-evaluation, with most evaluations measuring intrinsic capabilities without external safeguards; CBRN assessments used earlier checkpoints and acknowledge that real-world constraints like lab access were not factored in. Adversarial robustness aims to increase attack friction rather than fully eliminate bypasses, threshold determinations rely on internal GCI/CCL/TCL methodologies that cannot be independently verified, and health-related results are model evaluation scores, not evidence of clinical efficacy.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf)
