---
article_id: c46c6229b0082d5d9c83
source_content_hash: 2976559c3ce53db72bb963b0f4259472f6c370e45e6cdcd8b01014689f619fc5
source_summary_hash: 87b30b1295b7a480da2cec158b58739586581d04d240ec23140243c798a6ce93
generated_at: '2026-11-19T05:33:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency,'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:19+00:00'
  input_hash: 25bc754d6d3bc9d74fe3dcc5f9d851ba2846e180c55aa98e0361c5e772218770
---

# On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability

The Qwen team's technical report describes the Qwen3.8-Flash-Next architecture, a sparse MoE with 125B total parameters and 6B activated per token, plus a 51B n-gram embedding table hosted in host memory. Key components include layer-interleaved GDN and global attention (one full attention layer every four layers, replaced during CPT by the compressed-indexer Qwen Sparse Attention), a four-branch Gated Residual (GR) with element-wise gating, and an n-gram embedding layer at layer 2. On 14 pretraining benchmarks the base model beats the previous 397B-A17B generation on 8, with the rest within 2.6 points, using roughly 1/3 the activated parameters, 1/3 the training tokens, and 1/9 the training FLOPs. Optimization uses Muon (8 NS iterations) paired with AdamW in a division of labor, with refit hyperparameter scaling laws predicting larger batch size and learning rate; stress tests show GR is the key stability contributor, with Muon+GR showing zero loss spikes at 4x the optimal learning rate and full-scale training requiring no explicit activation control like qk-clip. The report notes loss and downstream accuracy do not always move together—for example, enlarging the n-gram vocabulary monotonically lowers loss but downstream gains saturate.

## Practical use

Useful for engineering teams designing large sparse MoE models: it provides concrete configurations and ablation data for GDN hybrid attention, the QSA sparse indexer (token budget K=2048, compression ratio r=4), and GR residual design. Its evaluation method weighing each change along loss/downstream, training-inference cost, and stability axes, plus kernel-level speedups of QSA prefill 7.6x and decode 4.9x at 1M context and rejected cases like noPE and sparse writes, can directly inform architecture selection and training configuration.

## Evidence and limitations

All results are Qwen-team-reported pretraining benchmarks with their own evaluation pipeline, covering model training and inference efficiency only, not wet-lab or clinical outcomes. Most ablations were run at intermediate scales (25B-A3B to 156B-A7B), extrapolation to larger scales rests on stress tests and scaling-law validation, some benchmark differences may fall within evaluation noise per the report's own admission, and n-gram embedding gains are more consistent on Chinese benchmarks while other tasks saturate or fluctuate.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3.8-Flash-Next/main/tech_report.pdf)
