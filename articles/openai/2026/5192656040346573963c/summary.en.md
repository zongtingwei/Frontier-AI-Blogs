---
article_id: 5192656040346573963c
source_content_hash: 6a5c6275c2fcd7001396d7b4897f99833ad08446a5da2b1b71d9b58e55c25b66
source_summary_hash: 5ed5b3b67bd0f4cfa505a061ecfbe1e145a9055c6200630e5d283f8f67ef3411
generated_at: '2026-11-13T15:21:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT-Rosalind-6 is a frontier reasoning model for biology, drug discovery,
  and translational
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 70402888f4b4098f6ad6d850929aa7a1cf903b859ed3395276af98949760769d
---

# GPT-Rosalind-6 System Card Addendum: Biological Capability Evaluations and Deployment Safeguards for a Frontier Life Sciences Reasoning Model

The report introduces GPT-Rosalind-6, a frontier reasoning model for biology, drug discovery, and translational medicine that shares GPT-6 Astra's weights, adds no training data or further post-training, and is available only through trusted access to vetted research institutions, companies, and government agencies, with fewer refusals on dual-use biological questions. At the highest reasoning budget, it scored 49.6% on MedChemBench v7 (versus 28.9% for its predecessor), 37.7% single-attempt success on GeneBench Pro v13 (16.7%), and 61.3% on LifeSciBench Gold (44.0%); Preparedness evaluations rated biology and chemistry High, below Critical, with refusal-adjusted results exceeding indicative thresholds on three of four High-capability evaluations, including 59.0% pass@1 on TroubleshootingBench, while all four Critical-capability evaluations remained below threshold: AAV capsid packaging prediction (Spearman 0.529), SHP2 function prediction (R² 0.38), coronavirus–ACE2 cell-entry screening (0.42), and phage–plasmid coevolution (NLL 13.41); cybersecurity was rated Critical based on the parent model's assessment, and AI self-improvement was below High. Safeguards include trusted-access vetting, model-level biological and cybersecurity boundaries, and monitoring and enforcement, with a 98.1% pass rate on the Severe biological safety benchmark and a 14.3% task success rate under historical jailbreak attacks.

## Practical use

The report details evaluation methods, scores, thresholds, and comparisons with the predecessor and parent model across three beneficial-capability benchmarks and eight biological-risk Preparedness evaluations, alongside deployment safeguards covering trusted access, enterprise security controls, and monitoring and enforcement, providing a reference for assessing access and risk management for frontier biological models.

## Evidence and limitations

All scores depend on the specified benchmark versions and reasoning budgets, and GeneBench used a configuration different from production; Critical thresholds are preliminary expert estimates that may change as evaluations improve, and the evaluations provide evidence of specific capabilities rather than a comprehensive test of biological harm capabilities. Safety benchmarks change between versions, preventing direct comparison with historical system cards; cybersecurity and AI self-improvement conclusions were inherited from GPT-6 Astra without retesting here, and some safety comparisons are descriptive only because evaluation versions and reasoning settings differ.

[Source](https://deploymentsafety.openai.com/gpt-rosalind-6/gpt-rosalind-6.pdf)
