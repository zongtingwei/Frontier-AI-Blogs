---
article_id: 5621652fa3b8c3c8a4da
source_content_hash: c45c5f276267beaa080a933c1adfc485804a2168a459bdc066a5e570d3174d72
source_summary_hash: 46f61e0d44b70a9c50d9dc9a864ae85b5b8544b2c6b70441f25624abaf575a46
generated_at: '2026-12-11T03:30:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: averaging 55.49% across the four harnesses versus 54.62%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:31:19+00:00'
  input_hash: f04a0717e1e931ba09affb0fb27f27e4aa924a61620598abddaa77ddc7339307
---

# Hy-Memory-30B-A3B: Attributed Reinforcement Learning for Long-Term Memory Writing

Tencent Hunyuan's technical report introduces Hy-Memory-30B-A3B (built on Hy3-30B-A3B, ~3B active parameters), a reusable long-term memory writing model that can replace a general LLM inside existing memory frameworks (Mem0, MemOS, and Hy-Memory with Chat/Working/Coding configs) without changing their architecture. Training is two-stage: Memory On-Policy Distillation, using a frozen Hy3 flagship model with top-50 reverse KL to distill each framework's writing protocol on student-generated memory-bank states, followed by Memory RL with rewards weighted 1/2/0.3 from per-chunk failure-surface probes (PRM), cross-chunk outcome questions attributed via gold facts (ORM), and a bank-growth penalty, using chunk-level GRPO for credit assignment and carrying optimal-policy memory banks across windows. Reward data comprises ~164k positive probes, 8,599 traps, and ~60.8k outcome questions over 12,671 windows and 57,616 chunks. On six metrics over a fixed 20% benchmark subsample (LoCoMo Judge, LongMemEval, PersonaMem-v2, Travel SPS, Shopping PS, CMB), the model ranks first across all four harnesses plus the untrained EverMemOS, with a macro average of 55.49% versus Claude Opus 5 at 54.62%, DeepSeek V4.1 Flash at 53.64%, and the Hy3-A3B baseline at 47.66%; its largest edge over Opus 5 is on the held-out EverMemOS (+2.86 points).

## Practical use

Shows how to train a cross-framework memory writer via two-stage on-policy distillation plus attributed RL, detailing failure-surface-driven reward data construction, chunk-level credit assignment, trap probes, bank-growth penalties, and engineering lessons on silent training failures. Model weights and evaluation code are open-sourced as a reference for building or tuning the writing side of external memory systems.

## Evidence and limitations

Evaluation uses a fixed 20% benchmark subsample, and the 0.01–0.02-point leads on MemOS and Hy-Memory are not statistically significant; attribution is evidence-based rather than counterfactual and cannot prove specific writes caused correct answers. The report omits ablations such as chunk-level vs. window-level GRPO; reward data covers only Chat/Working/Coding scenarios with EverMemOS as a single held-out framework, and results are deterministic scores from the authors' own evaluation pipeline under fixed settings.

[Source](https://arxiv.org/pdf/2610.22196)
