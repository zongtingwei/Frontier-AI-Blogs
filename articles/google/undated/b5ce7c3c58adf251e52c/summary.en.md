---
article_id: b5ce7c3c58adf251e52c
source_content_hash: ab362855a8ede887607b430d1ff9832b5f68f6856ac8d86d443dd46b37d8f57a
source_summary_hash: 0981c334479a1dd89a3860efe2118b849d618ec916fc2873490bba432f1ac3b0
generated_at: '2026-11-16T15:51:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'We identify four areas of risk: misuse, misalignment, mistakes, and
  structural risks'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 2ab7485581150b8cf58712dcc6032a978a4c435908c56e8ecfaae9171db4f3a3
---

# An Approach to Technical AGI Safety and Security

Google DeepMind's technical report outlines its approach to severe AGI risks, dividing them into misuse, misalignment, mistakes, and structural risks, and focusing technical mitigation on the first two. For misuse, the strategy is preventing malicious actors from acquiring dangerous capabilities, using dangerous capability evaluations and threat modeling to set capability thresholds, then layering secure post-training, jailbreak resistance, capability suppression, monitoring, access restrictions, and model weight security (e.g., encrypted processing in hardware enclaves), backed by red-teaming and inability/control safety cases. For misalignment, it proposes two lines of defense: model-level work such as amplified oversight (e.g., AI debate), steering model behavior, and robust training to build aligned models, and system-level measures borrowed from computer security that treat models as untrusted insiders via monitoring, sandboxing, and least-privilege access control. It also discusses enablers like uncertainty estimation, interpretability, and safer design patterns, and grounds the approach in five core assumptions, including continuation of the current paradigm, no human capability ceiling, possible development before ~2030 of Exceptional AGI (Level 4) matching or exceeding the 99th-percentile skilled adult, and approximate continuity of capabilities.

## Practical use

Offers a frontier lab's technical mitigation roadmap for severe AGI risks, covering dangerous capability evaluations and threshold setting, defense-in-depth designs against misuse and misalignment, how to build safety cases (inability, control), and research priorities in interpretability and uncertainty estimation—useful as a reference framework for AI safety research, evaluation design, and governance discussions.

## Evidence and limitations

The report frames itself as a research agenda, not a solution; many techniques are immature (interpretability is early-stage, and capability suppression/unlearning effects are contested). It covers only risks within foreseeable capability ranges, explicitly excluding structural risks, mistakes, governance, and superintelligence; it depends on assumptions like paradigm continuation and approximate capability continuity, and its AI timeline and acceleration-growth discussion is predictive analysis, not empirical findings.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/An_Approach_to_Technical_AGI_Safety_Apr_2025.pdf)
