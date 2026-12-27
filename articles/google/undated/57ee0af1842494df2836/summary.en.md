---
article_id: 57ee0af1842494df2836
source_content_hash: 13ee43a6a0c85fcd2875dab5d814d87f9fd3b10880781363cc8617bcce58c2ec
source_summary_hash: 37086e907172d41671481b4d5bc8e32e5c7ced76198e08626a2d44661f178d49
generated_at: '2026-12-27T00:50:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Gemini Helium improves indirect

  prompt injection robustness and several key agentic behavior and alignment benchmarks'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-27T00:50:52+00:00'
  input_hash: 44b58fbbd65dc577a4d9c2832299615cc9a6f750cfb11da64ac820fd0db58269
---

# Gemini Helium Safety & Security Report (December 2026)

This report summarizes safety, security, and alignment testing of Gemini Helium, evaluated mostly without external production safeguards or search grounding, and compared with Gemini Hydrogen, Neon, Argon, and Carbon. On frontier safety, MCC evaluations found no substantial capability gain over Argon; Helium did not reach the chemistry/radiological/nuclear TCL, harmful manipulation, or ML R&D CCL, but targeted assessments could not rule out Uplift Level 1 CCL in biology and cybersecurity, so layered safeguards were deployed for release. No confirmed scheming, sabotage, or oversight evasion was found in alignment and CoT transparency evaluations; the SSA TCL was untested, so AI controls and monitoring were conservatively applied. Defenses include training (SFT, RL, distillation), inference-time classifiers and introspection probes, post-launch monitoring and account enforcement, AI control, and Fairwind trusted access. Key results: 1.3% overall attack success rate across 15 attacks on Gray Swan IPI Benchmark 2.0; 70.5% Pass@1 on CWE-bench v2 (Hydrogen: 68.1%); 0.1% CBRN policy violation rate and 19.7% benign refusal rate in conversational CBRN evaluations; 0.09% agentic misalignment rate; lowest sycophancy among comparisons, but a closed-book AA-Omniscience hallucination rate of 18.1%, higher than two comparison models. Limitations: evaluation sets are updated over time, so results are not directly comparable with prior reports; capability assessments were run on the safeguard-free model, and residual risk judgments rely on Google's official assessment framework.

## Practical use

Serves as a worked example of frontier model safety evaluation methodology: the FSF CCL/TCL threshold process, adaptive prompt-injection red teaming (QSR/OSR, Survival@N metrics), cybersecurity defensive-capability benchmarks (SEC-bench Pro, WebExploitBench, AutoBaxBench), and alignment evaluations for health, mental health, and robotics safety—useful for safety researchers and policymakers studying evaluation dimensions and layered-defense architecture.

## Evidence and limitations

Results are primarily Google DeepMind self-reported; some benchmarks were evaluated by third parties (Gray Swan, Collinear AI) but the test environments and harnesses were vendor-configured, and CCL/TCL decisions rest on internal MCC and GCI metrics. Safeguard effectiveness reflects increased attack friction rather than eliminated risk; the higher closed-book hallucination rate and slightly reduced refusal tone are known trade-offs, and behavior changes across versions mean the data do not represent other models or other times.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf)
