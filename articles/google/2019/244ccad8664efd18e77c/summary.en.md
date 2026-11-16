---
article_id: 244ccad8664efd18e77c
source_content_hash: 202e40bc35847641d3185802b65700d1529cb968bd84b4cb33eef51e280b7670
source_summary_hash: 160a9238f865475f740f9c8c915c6c0418f0adfb1bd4404fd6f308e22b50e704
generated_at: '2026-11-16T15:50:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The key principle of the Compressive Transformer is to compress these
  old memories, instead of discarding them
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:42+00:00'
  input_hash: 527f0e669d18a08b4aef7c37e397347cad7bda01754eda37735ed47ff08a8c6c
---

# Compressive Transformers for Long-Range Sequence Modelling

DeepMind's technical report proposes the Compressive Transformer, which builds on TransformerXL by mapping old memories via a compression function (at compression rate c) such as 1D convolutions, pooling, or most-used, instead of discarding them, and explores auxiliary compression losses including BPTT, autoencoding, and attention reconstruction, with attention reconstruction loss performing best. Evaluations: 0.97 bpc on Enwik8 character-level language modelling, 17.1 perplexity on WikiText-103 (a 1.2-point improvement over TransformerXL, with roughly 20% gains on rare words); on the newly built book-length benchmark PG-19 (28,752 books, ~11GB of text) a 36-layer model achieves test perplexity 33.6 versus TransformerXL's 36.3; in 24kHz speech modelling it slightly outperforms WaveNet and TransformerXL, and it reaches human-level performance on an object-matching memory task with the IMPALA RL agent. The report also finds that lowering the optimization update frequency improves generalization in long-context training.

## Practical use

Explains concrete methods and ablation findings for extending attention's temporal range by compressing old activations, including how to choose compression functions and auxiliary losses; PG-19 construction details and statistics are useful for comparing long-context language models; training experience such as update frequency and memory-size sweeps (e.g., best compressed memory of 3072 on Enwik8) can be applied directly to reproducing long-sequence experiments.

## Evidence and limitations

Results reflect the training setups and hardware available at publication (TPUv3, V100); speech experiments trained for only about a week without full convergence, and the authors note conclusions await further training. RL experiments cover a single DMLab-30 memory task with 3 seeds; the authors state the method offers limited benefit on tasks lacking long-range reasoning, and PG-19 results serve only as an initial baseline for that benchmark.

[Source](https://arxiv.org/pdf/1911.05507)
