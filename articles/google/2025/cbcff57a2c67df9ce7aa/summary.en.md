---
article_id: cbcff57a2c67df9ce7aa
source_content_hash: 5bd68f3302287b67878c4494cae80bf01be8cc3b6ac6decf3ae5f45333850189
source_summary_hash: 4620b16f1a485f804e8b6ab567554d51adb749873398307b13c0fabfc5932bcf
generated_at: '2026-11-19T05:33:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Open X-Embodiment: Robotic Learning Datasets and RT-X Models'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:19+00:00'
  input_hash: a8b35a06c1b7da372507b2f29ffd3dc43d7afaba46a7a7d7fc6081445a8be7f7
---

# Open X-Embodiment: Robotic Learning Datasets and RT-X Models

This technical report describes the Open X-Embodiment (OXE) collaboration, in which 21 institutions pooled 60 datasets into a standardized collection (RLDS/tfrecord format) of over 1 million real robot trajectories spanning 22 embodiments, including Franka, xArm, Google Robot, WidowX, and quadrupeds; the report states it covers 527 skills (160,266 tasks). Building on RT-1 (a 35M-parameter Transformer policy) and RT-2 (a vision-language-action model representing actions as text tokens), the authors trained RT-X models: RT-1-X on a mixture of robot data across 9 arms, and RT-2-X (55B, based on PaLI-X) co-fine-tuned with vision-language data at roughly a 1:1 ratio. Evaluation involved 3,600 real robot trials across 6 robots: RT-1-X beat the original methods on 4 of 5 small-data domains with about 50% higher average success rate, underperformed single-dataset RT-1 on large-data domains (Bridge, RT-1 data) due to underfitting while RT-2-X outperformed both, and RT-2-X scored 75.8% on emergent skills versus RT-2's 27.3% (roughly 3x). Ablations show web pretraining, model capacity (55B vs 5B), and image-history inputs are critical for generalization.

## Practical use

Gives robot learning researchers a reference for cross-embodiment data formats, RT-1-X/RT-2-X pretrained checkpoints and training recipes, plus an empirical baseline for measuring positive transfer from multi-robot data mixtures. The ablation tables help judge how model capacity, web pretraining, and data composition affect generalization.

## Evidence and limitations

Results are limited to manipulator tasks and the report's evaluation setups (e.g., WidowX, Google Robot); robots with very different perception and actuation modalities and generalization to new embodiments were not studied. RT-1-X's underfitting on large data domains shows small models do not always benefit from cross-embodiment data, and the positive-transfer conclusions depend on the report's baselines and data mixtures and cannot be generalized.

[Source](https://arxiv.org/pdf/2310.08864)
