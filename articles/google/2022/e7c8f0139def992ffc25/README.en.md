# RETRO: Retrieval-augmented autoregressive language models drawing from a multi-trillion-token database

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/1b3e89b589b73d51ca76cb7d98f22fa5438f8b13e05363613bc6b3199f9777f4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-02-07

DeepMind's Retrieval-Enhanced Transformer (RETRO) is a semi-parametric language model. Input sequences are split into 64-token chunks, and for each chunk k neighbors are retrieved via frozen BERT embeddings and SCaNN approximate nearest-neighbor search from a MassiveText database of up to ~2 trillion tokens, integrated into the decoder through a differentiable retrieval encoder and chunked cross-attention (CCA), with 2 neighbors per chunk during training. Trained in JAX/Haiku, it was evaluated on C4, Wikitext103, Curation Corpus, Lambada, The Pile, and a Wikipedia Sept 2021 set collected after training. Key results: the 7.5B RETRO matches GPT-3 and Jurassic-1 on The Pile with roughly 25x fewer parameters, outperforming Jurassic-1 (178B) and Gopher (280B) on most test subsets; retrieval gains stay constant from 150M to 7B scale and grow with database size and neighbor count (up to 40 for the 7B model). The report also proposes leakage-aware evaluation filtering by longest-common-substring ratio between evaluation and training chunks, showing retrieval benefits persist on evaluation chunks with only 12.5% overlap (fewer than 8 consecutive tokens), suggesting gains are not just test-set leakage.

## Practical use

Useful for understanding large-scale retrieval-augmented language modeling: how chunk-based retrieval achieves ~10ms queries with linear overhead over trillion-token databases, how to 'Retrofit' a pretrained transformer into a retrieval model using under 10% extra parameters (reaching near from-scratch performance with only 3% of pretraining sequences), and how to quantify test-set leakage in models with retrieval paths. The included ablations (neighbor versus continuation contributions, cross-attention frequency, neighbor count) are directly relevant for designing retrieval-augmented models.

## Evidence and limitations

Results are DeepMind's own language modeling and Natural Questions evaluations: the 7.5B model scores 45.5% exact match on Natural Questions, below FiD, and underperforms its own non-retrieval baseline on the dm_mathematics and ubuntu_irc subsets. The best Wikitext103 perplexity (3.92 with full MassiveText) is partly attributable to incompletely deduplicated leakage. The report also notes retrieval models can amplify privacy risks by copying training data, and that bias, toxicity, and new biases from retrieval choices need further study.

[Source](https://arxiv.org/pdf/2112.04426)
