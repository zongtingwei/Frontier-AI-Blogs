---
article_id: ba5d78458d463394c396
source_content_hash: 75184fcf86b6017c255c9435784167ebd870301c8b25742f547d97d6bf08bec9
source_summary_hash: aaf297fdf0cee883b762d448bdad60815271bd0e627c7f5be6505e571910a7f4
generated_at: '2026-11-16T15:51:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'We tested RN-augmented networks on three tasks: visual question answering'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: a73908d9fe26109e25469bcd28b4e555a5176a8fb9f657c12aa823ec656f92de
---

# A simple neural network module for relational reasoning

This technical report introduces Relation Networks (RN), a plug-and-play module that takes a set of objects as input, computes a relation function gθ over all object pairs, and aggregates the results by summation, so relational reasoning is built into the architecture rather than learned explicitly. When trained end-to-end with CNNs or LSTMs, RNs induce upstream modules to develop object-like representations. On CLEVR visual QA from pixels, CNN+LSTM+RN reached 95.5% overall accuracy, beating the best general visual QA model at the time by about 27 points and surpassing the human level of 92.6%; training from state descriptions achieved 96.4%. On their self-built Sort-of-CLEVR, CNN+RN exceeded 94% on both relational and non-relational questions while CNN+MLP managed only about 63% on relational ones, showing standard convnets lack general relational reasoning. RN-augmented networks passed 18/20 bAbI text QA tasks with a 2.1% error rate on induction, and on simulated MuJoCo mass-spring systems achieved 93% on connection inference and 95% on system counting, while a comparable-size MLP stayed near random.

## Practical use

Readers get the mathematical definition of the RN module (gθ over pairs i,j aggregated by fφ), full architectures and training hyperparameters for three input forms (CNN feature-map cells, state-description matrices, LSTM sentence embeddings), and reproducible benchmark numbers for relational tasks, plus failure-case analysis (heavy occlusion, tasks needing precise localization) and the composition of Sort-of-CLEVR in the appendix.

## Evidence and limitations

Results cover only synthetic benchmarks tested in the report (CLEVR, Sort-of-CLEVR, bAbI, simulated mass-spring systems), not real-world images or open-domain tasks; RN computes n² pairs for n objects, a quadratic complexity the authors acknowledge, with proposed pruning via attention left unimplemented. The 96.9% comparison model on CLEVR used extra functional-program supervision and is not directly comparable, and the dynamic-system work is simulation-based with only a preliminary transfer demonstration to real motion-capture data.

[Source](https://arxiv.org/pdf/1706.01427)
