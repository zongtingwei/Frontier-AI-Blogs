# GamePad: A Machine-Learning Environment for Coq Theorem Proving

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/77c77676368e1775f8077d7625c3ad69927dc8f8cff55f16f197b24f917496fb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-12-21

GamePad modifies Coq's tactic interpreter to record intermediate proof states, exposes proof trees, steps, and intermediate- and kernel-level expressions as Python data structures, and provides an interactive proof-generation interface while leaving the proof checker unchanged; its models embed expression-tree structure and variable scope, with embedding sharing and dynamic batching reducing computational overhead. In a simple algebraic-rewriting experiment trained on 400 theorems and tested on 50 independent expressions, single-step tactic prediction reaches 95% accuracy, but greedy generation without backtracking completes only 14 proofs; all 50 are completed only when a deterministic program repairs failed steps, averaging one repair per proof. Experiments on real proofs extract 1,602 lemmas and 83,478 proof states from the Feit–Thompson formalization and split them 8:1:1 by lemma to avoid overly optimistic evaluation from correlated states within a proof; the kernel-level TreeLSTM achieves 68.44% accuracy on remaining-step bins and 60.63% on tactic classes, outperforming constant and SVM baselines, but these classification results do not demonstrate automatic completion of the theorem's proof.

## Practical use

The work provides a reference for constructing Coq proof-trace datasets and comparing structured state representations and tactic-prediction models. The gap between single-step accuracy and complete-proof success offers a concrete example for designing end-to-end evaluations.

## Evidence and limitations

End-to-end generation is tested only on a manually designed, simple rewriting task without backtracking. Real-proof experiments primarily evaluate classification, argument prediction covers only local-context identifiers, and the system does not synthesize arbitrary Coq terms or new propositions needed by have; reinforcement learning and more complex search remain future directions.

[Source](https://arxiv.org/pdf/1806.00608)
