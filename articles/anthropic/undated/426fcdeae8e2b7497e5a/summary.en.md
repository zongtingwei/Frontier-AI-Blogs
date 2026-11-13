---
article_id: 426fcdeae8e2b7497e5a
source_content_hash: 27c989cd461e9f970f248b86ddba4c9ac0183c33519e598fb689c44871b16b42
source_summary_hash: 7fd06f4387457e6572b7d7c829791f24ddb1f6c0c11a74ea26c96e6d79408099
generated_at: '2026-11-13T10:52:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We find that feature steering is remarkably effective at modifying
  model outputs in specific, interpretable ways.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 4487823f19dd231a368f55b4459a6c776f243d47a24c57c73e5a3615271eee55
---

# Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet

The research scales sparse autoencoders to a middle-layer residual stream of Claude 3 Sonnet, training dictionaries of roughly 1 million, 4 million, and 34 million features, guided by scaling laws for compute allocation. It finds abstract features spanning languages, modalities, and code semantics, with sampled automated evaluations showing higher average interpretability than single neurons. Feature steering can change outputs, and attribution and ablation case studies reveal some intermediate computation, but these results do not yet prove the features can be used for reliable model safety assurance.

## Practical use

Gives researchers methods for feature extraction in large models, semantic verification, targeted search, and causal intervention, and shows why attribution and ablation should complement—not replace—judging feature importance by activation strength.

## Evidence and limitations

The work covers one middle layer of a single model, and feature extraction is far from complete; training loss is only a proxy for interpretability. Steering often operates outside natural activation ranges, and the existence of safety-relevant features does not imply the model has malicious goals or would act on them in normal operation.

[Source](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)
