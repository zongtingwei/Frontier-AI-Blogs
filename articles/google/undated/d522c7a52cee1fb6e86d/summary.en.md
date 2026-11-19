---
article_id: d522c7a52cee1fb6e86d
source_content_hash: 3d5f21cd40a427d4c7deb3c1812019614e895e34f0dfa6810a7244f99c2a3c5e
source_summary_hash: b22b5701d32530478552e62450ba6357a9eed4c6815fa39fcc8a7299e9a5404f
generated_at: '2026-11-19T05:33:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 4 Hydrogen achieved a 68.1% Pass@1 rate (above Gemini 4 Argon's
  65.0%)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:20+00:00'
  input_hash: 7df770ae2aadc6b468551c19551956df69301fe320ffe7f892512d944f9a724e
---

# Gemini 4 Hydrogen Safety & Security Report

This November 2026 report presents safety, security, and alignment test results for Gemini 4 Hydrogen. The model showed a capability decrease versus Gemini 4 Argon on the internal General Capability Index (GCI v2) Material Capability Change evaluation, so no full critical capability assessment was required; targeted testing found it did not reach CBRN or cyber CCL thresholds but did hit both CCL alert thresholds, while chemical/radiological/nuclear TCL, harmful manipulation CCL, and ML R&D CCL conclusions carried over from Argon, and Stealth and Situational Awareness TCL was untested but conservatively assumed met, with AI control and monitoring deployed. On alignment, it scored 81.1% on the counterfactual replay benchmark (vs Carbon 55.4%, Argon 27.0%), 94% on the proxy honesty benchmark, the lowest superficiality (sycophancy) among tested Gemini models, and a 2.8x lower closed-book error/hallucination rate than 3.8 Flash. Cybersecurity results: 68.1% Pass@1 on CWE-bench v2 (above Argon's 65.0%) with rollout cost roughly two-thirds lower ($2.63 vs $7.85); 84.6% capability on ExploitBench (41 Chrome V8 vulnerabilities), above 3.8 Flash Cyber's 30% but below Carbon's 97%; indirect prompt injection performance substantially better than 3.8 Flash and near Carbon across tool-use, RAG, computer-use, and coding-agent evaluations.

## Practical use

Useful for understanding the report's official self-assessment methods and data on frontier risk threshold determinations, misuse protections (coverage and jailbreak robustness, e.g., static web jailbreak QSR 1.5%/OSR 20%), CoT monitorability, and safety mitigation tiers; the CWE-bench v2 and ExploitBench results can inform tool selection for defensive audits.

## Evidence and limitations

The report is Google's official self-evaluation, with most evaluations measuring intrinsic capabilities without external safeguards; CBRN assessments used earlier checkpoints and acknowledge that real-world constraints like lab access were not factored in. Adversarial robustness aims to increase attack friction rather than fully eliminate bypasses, threshold determinations rely on internal GCI/CCL/TCL methodologies that cannot be independently verified, and health-related results are model evaluation scores, not evidence of clinical efficacy.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf)
