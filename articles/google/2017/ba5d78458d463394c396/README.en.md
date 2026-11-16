# A simple neural network module for relational reasoning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c115123a511418ab46f04c4f9f78b6a569712960dbe9ca596d4edd6f0686d521.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-06-05

This technical report introduces Relation Networks (RN), a plug-and-play module that takes a set of objects as input, computes a relation function gθ over all object pairs, and aggregates the results by summation, so relational reasoning is built into the architecture rather than learned explicitly. When trained end-to-end with CNNs or LSTMs, RNs induce upstream modules to develop object-like representations. On CLEVR visual QA from pixels, CNN+LSTM+RN reached 95.5% overall accuracy, beating the best general visual QA model at the time by about 27 points and surpassing the human level of 92.6%; training from state descriptions achieved 96.4%. On their self-built Sort-of-CLEVR, CNN+RN exceeded 94% on both relational and non-relational questions while CNN+MLP managed only about 63% on relational ones, showing standard convnets lack general relational reasoning. RN-augmented networks passed 18/20 bAbI text QA tasks with a 2.1% error rate on induction, and on simulated MuJoCo mass-spring systems achieved 93% on connection inference and 95% on system counting, while a comparable-size MLP stayed near random.

## Practical use

Readers get the mathematical definition of the RN module (gθ over pairs i,j aggregated by fφ), full architectures and training hyperparameters for three input forms (CNN feature-map cells, state-description matrices, LSTM sentence embeddings), and reproducible benchmark numbers for relational tasks, plus failure-case analysis (heavy occlusion, tasks needing precise localization) and the composition of Sort-of-CLEVR in the appendix.

## Evidence and limitations

Results cover only synthetic benchmarks tested in the report (CLEVR, Sort-of-CLEVR, bAbI, simulated mass-spring systems), not real-world images or open-domain tasks; RN computes n² pairs for n objects, a quadratic complexity the authors acknowledge, with proposed pruning via attention left unimplemented. The 96.9% comparison model on CLEVR used extra functional-program supervision and is not directly comparable, and the dynamic-system work is simulation-based with only a preliminary transfer demonstration to real motion-capture data.

[Source](https://arxiv.org/pdf/1706.01427)
