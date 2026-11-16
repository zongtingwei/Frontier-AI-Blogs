---
article_id: c3ab01e47e614fe3cf33
source_content_hash: bf65d0286ac1718914ad9505918d3ccf5d0f9c97366eec8a4dfaf1018122d0cf
source_summary_hash: d5f3ec7cb57e329fc10ad3dcf034863aab3a7b5f055fb179ec98a8d68a223f7e
generated_at: '2026-11-16T15:51:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: based solely on attention mechanisms, dispensing with recurrence and
  convolutions entirely. Experiments on two machine translation tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: bd83447eaf5304992743c574bc79b3cefa2c7ea0474089ad1168954e95235b58
---

# Attention Is All You Need: Technical report proposing the fully attention-based Transformer architecture

The report introduces the Transformer, the first sequence transduction model relying entirely on attention mechanisms with no recurrence or convolutions. The architecture uses 6-layer encoder-decoder stacks (d_model=512), core scaled dot-product and multi-head attention (8 heads, d_k=64), position-wise feed-forward networks, sinusoidal positional encoding, residual connections, and layer normalization. On WMT 2014 English-German translation, the big model (trained on 8 P100 GPUs for 3.5 days) achieved 28.4 BLEU, over 2 BLEU above the prior best including ensembles; English-French achieved 41.8 BLEU, the best single-model result, at far lower training cost. Ablations show head count, d_k size, model size, and dropout all affect quality, and sinusoidal positional encoding performs nearly identically to learned embeddings. The model also generalized to English constituency parsing, with a 4-layer Transformer reaching F1 of 91.3 in the WSJ supervised-only setting and 92.7 semi-supervised.

## Practical use

Explains the design motivation and implementation details of self-attention, multi-head attention, and positional encoding; provides complete training settings (data scale, optimizer warmup, regularization, inference hyperparameters) and ablation tables useful for reproducing baselines or designing architecture variants; Section 4's complexity and path-length comparison between self-attention, recurrence, and convolutions serves as a selection reference.

## Evidence and limitations

Evaluation covers only machine translation and English constituency parsing; no modalities beyond text are addressed. BLEU and training cost are author-reported figures based on GPU-estimated FLOPs; parsing F1 does not exceed some generative and multi-task methods; Table 3 perplexity is word-piece-based and not directly comparable to word-based results.

[Source](https://arxiv.org/pdf/1706.03762)
