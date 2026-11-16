# Attention Is All You Need: Technical report proposing the fully attention-based Transformer architecture

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces the Transformer, the first sequence transduction model relying entirely on attention mechanisms with no recurrence or convolutions. The architecture uses 6-layer encoder-decoder stacks (d_model=512), core scaled dot-product and multi-head attention (8 heads, d_k=64), position-wise feed-forward networks, sinusoidal positional encoding, residual connections, and layer normalization. On WMT 2014 English-German translation, the big model (trained on 8 P100 GPUs for 3.5 days) achieved 28.4 BLEU, over 2 BLEU above the prior best including ensembles; English-French achieved 41.8 BLEU, the best single-model result, at far lower training cost. Ablations show head count, d_k size, model size, and dropout all affect quality, and sinusoidal positional encoding performs nearly identically to learned embeddings. The model also generalized to English constituency parsing, with a 4-layer Transformer reaching F1 of 91.3 in the WSJ supervised-only setting and 92.7 semi-supervised.

## Practical use

Explains the design motivation and implementation details of self-attention, multi-head attention, and positional encoding; provides complete training settings (data scale, optimizer warmup, regularization, inference hyperparameters) and ablation tables useful for reproducing baselines or designing architecture variants; Section 4's complexity and path-length comparison between self-attention, recurrence, and convolutions serves as a selection reference.

## Evidence and limitations

Evaluation covers only machine translation and English constituency parsing; no modalities beyond text are addressed. BLEU and training cost are author-reported figures based on GPU-estimated FLOPs; parsing F1 does not exceed some generative and multi-task methods; Table 3 perplexity is word-piece-based and not directly comparable to word-based results.

[Source](https://arxiv.org/pdf/1706.03762)
