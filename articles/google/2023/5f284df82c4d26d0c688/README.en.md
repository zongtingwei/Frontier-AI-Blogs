# Sociotechnical Safety Evaluation of Generative AI Systems

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2c028d816dc79774f97f6f2f293521bf64cb97aa67ad45ebc2c41f521b8625c8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-10-31

This report (Google DeepMind, October 2023, arXiv:2310.11986v2) proposes a three-layered sociotechnical framework for evaluating generative AI safety: capability evaluation, human interaction evaluation, and system impact evaluation, with each layer adding contextual factors to judge whether a capability poses actual harm risk. Based on a review of evaluation methods as of October 10, 2023, it maps roughly several hundred existing evaluations across six harm areas (representational harms and toxicity, misinformation, information and safety, malicious use, human autonomy and integrity, and socioeconomic and environmental harms) and the three-layer framework, identifying three gaps: most risk areas lack evaluations, human interaction and system-level evaluations are scarce, and about 75% of evaluations target only text outputs (only 4 for audio, zero for video). The report proposes risk operationalization with validity assurance, method selection per layer, and feasible steps to fill multimodal evaluation gaps (e.g., reusing existing evaluations, transcribing non-text outputs, model-driven evaluations), and demonstrates full operationalization of the three layers using misinformation as a case study.

## Practical use

Evaluation practitioners can use the three-layer framework to design evaluation schemes and its risk operationalization steps (operationalized definitions, validity checks, cross-validation) to build new benchmarks. Developers and policymakers can consult the Section 3 gap list and Section 5 role-and-responsibility allocation to determine which evaluation layer they are responsible for and prioritize actions; the appendix's per-layer method lists and the misinformation case study can serve directly as templates for evaluation design.

## Evidence and limitations

The review only includes evaluations already applied to generative AI systems and codes only by output modality; the mapping is a snapshot as of October 2023 and is not guaranteed comprehensive. The report provides no evaluation results for any specific model—the framework and gap analysis are methodological recommendations—and the authors note that evaluations are never complete or value-neutral and must be supplemented by post-deployment monitoring and governance mechanisms.

[Source](https://arxiv.org/pdf/2310.11986)
