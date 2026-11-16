# Neural Transducer: An Online Sequence-to-Sequence Model Using Partial Conditioning (NIPS 2016)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f11e8a82118d31913aad04e823f1ad1c49ca0725bf68b4a925a3f2a62e759213.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-12-05

The report proposes Neural Transducer, a sequence-to-sequence variant in which input arrives in fixed blocks of size W. A transducer RNN predicts within each block using the encoder's features for that block and its own hidden state carried across blocks, emitting zero or more symbols and marking block end with <e>, so output is produced incrementally without recomputation as input arrives. Because the discrete emit decisions are hard to backpropagate through, training uses a dynamic-programming-like algorithm to approximately find optimal alignments (alignment caches refreshed roughly every 100-300 sequences, akin to experience replay), with beam search at inference. Experiments: 0% error on an addition toy task; on TIMIT phoneme recognition, a 3-layer unidirectional LSTM encoder plus 3-layer LSTM transducer with LSTM attention achieved 20.8% phoneme error rate (PER), 19.8% with Kaldi GMM-HMM alignments; a 3-layer bidirectional LSTM encoder version reached 18.7% (vs. a previous seq2seq best of 17.6%). The report also found that without attention, a well-chosen block size (W=8) matched the attention version, carrying the transducer hidden state across blocks substantially lowered PER (34.3% to 20.6% at W=15), and partial conditioning naturally mitigates attention loss on long sequences.

## Practical use

Offers a modeling approach between CTC and classic seq2seq for tasks needing streaming output (e.g., real-time speech recognition, simultaneous translation) or very long sequences; the block-level dynamic-programming training algorithm, ablation on cross-block state, and block-size vs. attention comparisons inform online prediction model design.

## Evidence and limitations

Main results rest on TIMIT phoneme recognition and small toy tasks, with limited vocabulary and task scale; the comparison to published seq2seq results (17.6%) did not control for regularization, and the authors say they did not explore it; no validation on real online translation or large-scale speech recognition systems.

[Source](https://proceedings.neurips.cc/paper_files/paper/2016/file/312351bff07989769097660a56395065-Paper.pdf)
