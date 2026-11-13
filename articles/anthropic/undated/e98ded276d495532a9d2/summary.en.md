---
article_id: e98ded276d495532a9d2
source_content_hash: f828875479b1d99481555a8cf502aac72de5c442af72e7254d9be3722f4b2b8a
source_summary_hash: 82feae62dfde95786964de99c712701bb3acca65010bf8036add3dbc29f27d6e
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: language models maintain a privileged set of internal representations,
  available for report, modulation, and flexible internal reasoning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: 4f0bac2de88b5d4ee2cf491dfb40531f0545e872ac2cc06f7f997eccee9faa1c
---

# Verbalizable Representations Form a Global Workspace in Language Models

The article introduces the Jacobian lens (J-lens), which reads verbally reportable concepts from model internals via cross-context-averaged Jacobian matrices, with their sparse combinations characterized as J-space. Experiments involving replacement, injection, and ablation in Claude models found these representations support verbal report, instruction modulation, internal reasoning, and flexible generalization; suppressing them harms some complex reasoning, while much routine text processing continues. The study also presents audit cases identifying unstated strategies and reports that counterfactual reflection training improved behavior on two honesty benchmarks, with gains partially or largely reversed by ablating the relevant representations.

## Practical use

Gives researchers a method to read unexpressed intermediate concepts, localize reasoning steps, and test their causal roles; after precomputation each layer can be read out via matrix multiplication, making it a supplementary safety-auditing tool. The counterfactual reflection training results offer an experimental reference for influencing model behavior through auxiliary reflection text.

## Evidence and limitations

Evidence comes mainly from the studied Claude models and limited tasks, and cannot establish subjective experience or full replication of the human brain's workspace. J-lens is largely constrained by single-token vocabularies, struggles to express relations between concepts, and some readouts are uninterpretable; automated misaligned behavior could bypass J-space. Reflection training gains come from model-scored benchmarks, and broad generalization remains undetermined.

[Source](https://transformer-circuits.pub/2026/workspace/index.html)
