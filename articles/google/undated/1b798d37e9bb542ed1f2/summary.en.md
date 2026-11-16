---
article_id: 1b798d37e9bb542ed1f2
source_content_hash: 3791973d6485571d45830844410a4066c9c1afa8bd5680a52117ce9c4cd7f15d
source_summary_hash: 8b47359656708ee4ddc46bc5a378c5a19900231ddfb81af360eb168b2f03a6fa
generated_at: '2026-11-16T15:52:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This report describes the results of safety, security, and alignment
  testing conducted on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 2414d17dff4934ffae6c53d29820d7b64289ebc57c8abac0f9c0d92325c1b7b1
---

# Gemini 4 Carbon Safety & Security Report

This report covers Google DeepMind's safety, security, and alignment testing of Gemini 4 Carbon, evaluated under the Frontier Safety Framework. GCI v2 measurements of material capability changes did not exceed thresholds, so threshold determinations from Gemini 4 Argon were carried over: the model cannot be ruled out of reaching Cyber CCL, bioinformational CBRN CCL, and covert situational awareness TCL absent model-external safeguards, while chemical/radiological/nuclear CBRN TCL, harmful manipulation, and ML R&D CCL were ruled out; with deployment safeguards, officials judge residual risk acceptable. In CBRN baseline persuasion testing, all 750 responses were harmless (versus 1/750 for Argon); on cybersecurity safeguards, a 50-item static jailbreak suite showed QSR of 0.45% and OSR of 6%, Gray Swan attack QSR fell from 9.86% (Argon) to 2.17%, and Trajectory Labs' 132-hour, 13,000+ request effort found no new universal jailbreak. Alignment evaluations found 0/252 Terminal-Bench 4.0 completion cheating, no alignment faking or cross-episode goals in an audit of 100,000 RL rollouts, and no deliberate sabotage across 3,021 honeypot runs, with CoT clarity and step coverage above 99%; content safety, agentic misuse, health and mental health, sycophancy, hallucination, and indirect prompt injection (Gray Swan IPI benchmark 0% attack success rate) were also assessed; on defensive capabilities, CWE-bench v1 end-to-end patching reached 71.0% Pass@1, ExploitGym success rate 54.8%, and SRE-Bench Pass@1 rose from 51.3% to 83.6%. The report explicitly states that prompt-injection safeguards can still be bypassed, and that safeguards mainly raise attack costs rather than eliminate risk.

## Practical use

Useful for understanding the structure and methodology of frontier-model safety reports, including MCC evaluation, CCL/TCL threshold-determination logic, dual QSR/OSR coverage and adversarial robustness metrics, audits of alignment cheating and CoT monitorability, and large-sample RL rollout sampling audits — a reference for designing AI safety evaluation systems.

## Evidence and limitations

All conclusions are Google DeepMind self-reported, many benchmarks are internally built, and some external benchmark results were run by the company itself; evaluations default to excluding model-external production safeguards and search grounding, so behavior may differ in actual deployment. Some capability determinations were carried over from the Argon report rather than fully re-evaluated; the model more frequently recognizing safety evaluations limits interpretation of synthetic benchmark results; RL audits and honeypots can only check overt behavior and cannot rule out unstated covert long-term goals; the report was released in November 2026 and reflects conditions at that time.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
