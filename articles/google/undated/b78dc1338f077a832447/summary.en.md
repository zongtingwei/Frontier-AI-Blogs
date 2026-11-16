---
article_id: b78dc1338f077a832447
source_content_hash: e4e19950fea3e5da8c533319c0b61f470e09d774e5e2379f567156dd626d173d
source_summary_hash: 599e360745edc3aa212400c402068ccd0abd418f698af63e8e418eec55568751
generated_at: '2026-11-16T15:51:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the first model in our next-generation Gemini 4 series and the most
  capable model Google
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 020bcb43947f7bdaee9766fd06b242d9ff2903c0dc188cfe04fc04670edb6b93
---

# Gemini 4 Argon Safety & Security Report

This October 2026 report is Google DeepMind's overview of safety, security and alignment testing for the first model in the Gemini 4 series. Under Frontier Safety Framework v3.1, evaluations spanned four risk domains (CBRN, cyber, harmful manipulation, and ML R&D/loss of control): the report cannot rule out that the model without added external safeguards could reach biological uplift CCL 1, cyber CCL, and deception and situational awareness TCLs; expert red-teaming found BIO-1 and BIO-2 scenarios scored 21.6 and 26.2 points above a web-search baseline, and CyScenarioBench estimated an average ~16.7x reduction in attack cost. Chemical, radiological and nuclear TCLs were excluded, and harmful manipulation plus two ML R&D CCLs did not reach thresholds. Mitigations use defense in depth: data filtering and SFT/RL training, inference-time classifiers and introspection probes, an AI control monitoring platform, and the Fairwind trusted access program; CBRN safeguards testing showed only 0.13% of 750 static tests yielded dangerous information, dual-use cyber/CBRN coverage evaluations showed near-100% refusal rates, and Gray Swan bio evaluation OSR per seed dropped to 4%. Alignment evaluation (10,000 RL rollouts with zero alignment faking and zero self-preservation signs) and CoT transparency evaluation showed default CoT readability above 99.97% with 98.15%–100% coverage, but evaluation awareness rose notably in this model (37.8%–60% in some scenarios), and no-CoT reasoning makes monitoring harder. The report also covers content safety, health and mental health, agentic alignment, indirect prompt injection robustness (lowest attack success rate on Gray Swan's IPI benchmark) and defensive cyber capabilities (68% Pass@1 on CWE-Bench v1).

## Practical use

Useful for understanding the full process and evidence structure of frontier model safety evaluation: CCL/TCL threshold determination methods, expert red-team scoring, AI control and CoT monitoring design, and a list of key assumptions about loss-of-control risk. It can serve as a reference for writing safety cases, designing red-team evaluations, or reviewing other vendors' safety reports, and its candid disclosure of evaluation awareness, CoT controllability, and monitoring coverage gaps is directly relevant to methodology discussions.

## Evidence and limitations

Conclusions rest on Google-reported internal benchmarks (e.g., GRB, CyScenarioBench, GCI v1) plus limited independent testing by a few external organizations (Faculty, Apollo, Gray Swan), with some internal benchmarks lacking publicly reproducible versions. Most risk-domain judgments use conservative 'cannot rule out threshold attainment' wording rather than quantitative upper bounds; alignment and CoT evaluations are limited by high evaluation awareness and modest sample sizes (e.g., 10,000 rollouts), so extremely rare behaviors cannot be excluded; and the report is a snapshot of the released version whose mitigation effectiveness rests on the vendor's own judgment.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)
