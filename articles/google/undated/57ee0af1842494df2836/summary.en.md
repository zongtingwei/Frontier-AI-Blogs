---
article_id: 57ee0af1842494df2836
source_content_hash: 926bd6c670cfd5c3a569f892b6de4cffe6151a4f6124ab99240607772b9c20b3
source_summary_hash: 58b46a0cb3de7f874b768d4e4ec4a9da791dd89cf599d42bbc9195dd0c4a4e7a
generated_at: '2026-12-19T07:10:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini Helium improves indirect​ ​prompt injection robustness and several
  key agentic behavior and alignment benchmarks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T07:11:26+00:00'
  input_hash: f5c8c7b1717a5885866f022eaf064fe0acad89c9f0b8ffab9cc220b285ad91b0
---

# Gemini Helium Safety & Security Report

This report presents the safety, security, and alignment testing results for Gemini Helium, based on the Gemini safety stack, mainly benchmarked against recent models such as Gemini Hydrogen and Gemini Neon. In the Material Capability Change assessment, Helium's GCI improvement over Gemini Argon did not reach the threshold, so no full critical capability assessment was required; CBRN, harmful manipulation, and ML R&D CCL threshold determinations carry over from Argon, but the biosecurity and cybersecurity CCLs could not be ruled out despite targeted testing, so layered mitigations such as input/output classifiers and activation introspection probes are deployed to keep residual risk below the threshold. Alignment and chain-of-thought transparency evaluations found no confirmed instances of scheming, sandbagging, or oversight subversion, and of 17 reviewable transcripts among 56 confirmed alerts during seven days of monitoring for an internal coding deployment, none involved deceptive reasoning. On indirect prompt injection, survival was 50.0% in Tool Use scenarios (vs. Hydrogen's 45.1%), 90.0% in Coding Agent (12 attempts), and 1.3% overall attack success rate on the Gray Swan IPI Benchmark 2.0 (15 attempts). For cyber defense, CWE-bench v2 reached 70.5% Pass@1 (Hydrogen 68.1%, Neon 70.7%), SEC-bench Pro 77.2% Pass@1, and AutoBaxBench generated functionally correct and secure code on 79.1% of tasks on an internal harness. Content safety and agentic misuse evaluations were comparable to Hydrogen and Neon; health evaluations scored 44.5 on HealthBench Hard and 77.6 on HealthBench Pro without retrieval; the updated agentic honesty benchmark pass rate was 67%; sycophancy was lowest but dryness slightly higher; closed-book hallucination rate was 18.1%, higher than Hydrogen (8.5%) and Neon (14.4%), with slightly weaker refusal tone. The SSA TCL was not tested and AI controls, monitoring, and security mitigations were conservatively applied as if the threshold were met.

## Practical use

Useful for understanding the official evaluation methods, threshold determination logic, and specific figures for Gemini Helium across frontier safety (CBRN, cybersecurity, loss-of-control), content safety, agentic alignment, prompt injection robustness, and cyber defense; it serves as a reference for comparing similar model safety reports, designing layered protections, or building agentic safety evaluations.

## Evidence and limitations

The report is self-published by Google DeepMind (December 2026); evaluations mostly use internal benchmarks and in-house autoraters with some LLM-as-judge results, and most were measured without model-external safeguards or search grounding, so they do not reflect production performance. The inability to rule out biosecurity and cybersecurity CCLs is based on targeted rather than complete assessments; the updated HonestBench, mental health evaluations, and autoraters are not directly comparable with prior reports; internal evaluations are updated over time so historical model figures may differ from earlier reports; cyber defense and exploitation evaluations measure model capability, not real-world deployment outcomes; and the robotics safety evaluations cover only high-level semantic safety reasoning, not hardware functional safety verification.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf)
