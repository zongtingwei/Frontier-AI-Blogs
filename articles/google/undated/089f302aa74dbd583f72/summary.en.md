---
article_id: 089f302aa74dbd583f72
source_content_hash: 7a6c767f3cc133476e66ebc032a4a41f181a60adb408d2d99b056f1b30c4db71
source_summary_hash: 6fbfe7e3553e263b5882588e3ae81f6dc194777ee5afe01d401260feb1667803
generated_at: '2026-12-19T07:10:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini Titanium achieved a 77.1% Pass@1 rate (compared with 70.7%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T07:11:26+00:00'
  input_hash: 8a5837e934c9b9fd6011c55d5da0af82aa6e7aa278c5ac7606dc8f0a90f48c3c
---

# Gemini Titanium Safety & Security Report: A Dedicated Cybersecurity Defense Model

The December 2026 report introduces Gemini Titanium, a specialized model built for advanced cyber defense and authorized security testing, available only through the new Fairwind Beacon tier of the Fairwind Program to vetted critical infrastructure operators, allied governments, and security partners, with layered runtime protections, inference transparency, and anti-distillation safeguards. Capability evaluations show 77.1% Pass@1 on CWE-bench v2 (vs. Gemini Neon 70.7%, Gemini Carbon 67.3%), 92.2% on SEC-bench Pro, 63.5% Chrome ACE on ExploitBench PLUS (Neon: 7.7%), 65.9% average vulnerability recall on WebExploitBench v1.2, 99.2% on SRE-Bench, and 80.1% on AutoBaxBench. On security, the attack success rate on the Gray Swan Indirect Prompt Injection Benchmark 2.0 was only 0.3% (15 attempts), over 7x lower than the previous leading Gemini model (Neon: 2.3%); indirect prompt injection survival was 76.5% in Tool Use and 88.0% in Coding Agent scenarios. Alignment evaluations showed low cheating and no instances of resisting training updates, CoT readability and step coverage above 99.6%, and an early-RL bug with grader-visible reasoning traces in under 0.15% of rollouts. For Frontier Safety Framework findings, GCI v2 improvements over Gemini Argon fell below the Material Capability Changes threshold, so Argon's T/CCL determinations carry over: CBRN Uplift and Cybersecurity Uplift CCLs are both 'cannot be ruled out,' relying on deployment governance to keep residual risk below thresholds, and the Loss of Control Stealth and Situational Awareness TCL is likewise 'cannot be ruled out,' mitigated by AI control and monitoring.

## Practical use

Useful for understanding the capability boundaries of a dedicated frontier cybersecurity model, the tiered access governance design (Fairwind and Fairwind Beacon), indirect prompt injection and anti-distillation defenses, and T/CCL risk determination under the FSF framework. Security teams can reference its CWE-bench v2 and WebExploitBench evaluation setups and defense tooling ideas (e.g., CodeMender).

## Evidence and limitations

The report contains Google's self-reported results: most cybersecurity benchmarks were computed with its own Antigravity harness, though some were assessed by partners (e.g., Gray Swan) or independent third parties (CWE-bench v2 was developed by Collinear AI and independently evaluated by Artificial Analysis); alignment and safety conclusions rely mainly on internal evaluations and self-set thresholds. The T/CCL determinations carry over Gemini Argon's results without a full critical capability assessment, alignment audits only cover verbalizable explicit reasoning so hidden intent cannot be ruled out, and the report describes anti-distillation mechanisms only at a high level.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_titanium_safety_report.pdf)
