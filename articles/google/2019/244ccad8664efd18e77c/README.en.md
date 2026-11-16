# Compressive Transformers for Long-Range Sequence Modelling

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/0c650936864a36739c8c34f4860e64fa01ab146c21494e0ebd3a701b4f608768.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-11-13

DeepMind's technical report proposes the Compressive Transformer, which builds on TransformerXL by mapping old memories via a compression function (at compression rate c) such as 1D convolutions, pooling, or most-used, instead of discarding them, and explores auxiliary compression losses including BPTT, autoencoding, and attention reconstruction, with attention reconstruction loss performing best. Evaluations: 0.97 bpc on Enwik8 character-level language modelling, 17.1 perplexity on WikiText-103 (a 1.2-point improvement over TransformerXL, with roughly 20% gains on rare words); on the newly built book-length benchmark PG-19 (28,752 books, ~11GB of text) a 36-layer model achieves test perplexity 33.6 versus TransformerXL's 36.3; in 24kHz speech modelling it slightly outperforms WaveNet and TransformerXL, and it reaches human-level performance on an object-matching memory task with the IMPALA RL agent. The report also finds that lowering the optimization update frequency improves generalization in long-context training.

## Practical use

Explains concrete methods and ablation findings for extending attention's temporal range by compressing old activations, including how to choose compression functions and auxiliary losses; PG-19 construction details and statistics are useful for comparing long-context language models; training experience such as update frequency and memory-size sweeps (e.g., best compressed memory of 3072 on Enwik8) can be applied directly to reproducing long-sequence experiments.

## Evidence and limitations

Results reflect the training setups and hardware available at publication (TPUv3, V100); speech experiments trained for only about a week without full convergence, and the authors note conclusions await further training. RL experiments cover a single DMLab-30 memory task with 3 seeds; the authors state the method offers limited benefit on tasks lacking long-range reasoning, and PG-19 results serve only as an initial baseline for that benchmark.

[Source](https://arxiv.org/pdf/1911.05507)
