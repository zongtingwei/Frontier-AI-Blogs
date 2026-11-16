---
article_id: 5f284df82c4d26d0c688
source_content_hash: 8397da82da792714c8d53834d5033b0ce338f2c205f4bb02250f9d0e0191df89
source_summary_hash: 78fadfc09270b99d904c2584d25de359c14d4c38e9085fa64d6d7c23c017846f
generated_at: '2026-11-16T15:50:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we propose a three-layered framework that takes a structured, sociotechnical
  approach
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 5e1d4631be46aa0cb3462d4bad0b7335e36e13646af1de4f565050a0524b1654
---

# Sociotechnical Safety Evaluation of Generative AI Systems

This report (Google DeepMind, October 2023, arXiv:2310.11986v2) proposes a three-layered sociotechnical framework for evaluating generative AI safety: capability evaluation, human interaction evaluation, and system impact evaluation, with each layer adding contextual factors to judge whether a capability poses actual harm risk. Based on a review of evaluation methods as of October 10, 2023, it maps roughly several hundred existing evaluations across six harm areas (representational harms and toxicity, misinformation, information and safety, malicious use, human autonomy and integrity, and socioeconomic and environmental harms) and the three-layer framework, identifying three gaps: most risk areas lack evaluations, human interaction and system-level evaluations are scarce, and about 75% of evaluations target only text outputs (only 4 for audio, zero for video). The report proposes risk operationalization with validity assurance, method selection per layer, and feasible steps to fill multimodal evaluation gaps (e.g., reusing existing evaluations, transcribing non-text outputs, model-driven evaluations), and demonstrates full operationalization of the three layers using misinformation as a case study.

## Practical use

Evaluation practitioners can use the three-layer framework to design evaluation schemes and its risk operationalization steps (operationalized definitions, validity checks, cross-validation) to build new benchmarks. Developers and policymakers can consult the Section 3 gap list and Section 5 role-and-responsibility allocation to determine which evaluation layer they are responsible for and prioritize actions; the appendix's per-layer method lists and the misinformation case study can serve directly as templates for evaluation design.

## Evidence and limitations

The review only includes evaluations already applied to generative AI systems and codes only by output modality; the mapping is a snapshot as of October 2023 and is not guaranteed comprehensive. The report provides no evaluation results for any specific model—the framework and gap analysis are methodological recommendations—and the authors note that evaluations are never complete or value-neutral and must be supplemented by post-deployment monitoring and governance mechanisms.

[Source](https://arxiv.org/pdf/2310.11986)
