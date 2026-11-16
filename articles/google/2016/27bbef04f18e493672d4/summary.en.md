---
article_id: 27bbef04f18e493672d4
source_content_hash: 62c20d011633b166f7898f30916856a3d0f84672bce5aa7a00cc62d0e4078c87
source_summary_hash: 07e98fdd1814dc65a994750cd30d5f5df1224be6fbdf441b1b8a733b9688dc3e
generated_at: '2026-11-16T15:51:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: and achieved a PER of 20.8% on the TIMIT test set
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: fb2f72be2d9fce999e1d5f104cae2d2f8fa22b0db4a420061bcf88fec1984091
---

# Neural Transducer: An Online Sequence-to-Sequence Model Using Partial Conditioning (NIPS 2016)

The report proposes Neural Transducer, a sequence-to-sequence variant in which input arrives in fixed blocks of size W. A transducer RNN predicts within each block using the encoder's features for that block and its own hidden state carried across blocks, emitting zero or more symbols and marking block end with <e>, so output is produced incrementally without recomputation as input arrives. Because the discrete emit decisions are hard to backpropagate through, training uses a dynamic-programming-like algorithm to approximately find optimal alignments (alignment caches refreshed roughly every 100-300 sequences, akin to experience replay), with beam search at inference. Experiments: 0% error on an addition toy task; on TIMIT phoneme recognition, a 3-layer unidirectional LSTM encoder plus 3-layer LSTM transducer with LSTM attention achieved 20.8% phoneme error rate (PER), 19.8% with Kaldi GMM-HMM alignments; a 3-layer bidirectional LSTM encoder version reached 18.7% (vs. a previous seq2seq best of 17.6%). The report also found that without attention, a well-chosen block size (W=8) matched the attention version, carrying the transducer hidden state across blocks substantially lowered PER (34.3% to 20.6% at W=15), and partial conditioning naturally mitigates attention loss on long sequences.

## Practical use

Offers a modeling approach between CTC and classic seq2seq for tasks needing streaming output (e.g., real-time speech recognition, simultaneous translation) or very long sequences; the block-level dynamic-programming training algorithm, ablation on cross-block state, and block-size vs. attention comparisons inform online prediction model design.

## Evidence and limitations

Main results rest on TIMIT phoneme recognition and small toy tasks, with limited vocabulary and task scale; the comparison to published seq2seq results (17.6%) did not control for regularization, and the authors say they did not explore it; no validation on real online translation or large-scale speech recognition systems.

[Source](https://proceedings.neurips.cc/paper_files/paper/2016/file/312351bff07989769097660a56395065-Paper.pdf)
