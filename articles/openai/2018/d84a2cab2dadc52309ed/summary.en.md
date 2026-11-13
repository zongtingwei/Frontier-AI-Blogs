---
article_id: d84a2cab2dadc52309ed
source_content_hash: 8a5762b793e060de544fab6ca984025b99a56b8841169944abf45139550cfae1
source_summary_hash: eae025b4891fa542b6b75d649a275afeb00f07004b70c1a5f2d7a3089c51e44a
generated_at: '2026-11-13T15:53:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We expose the proof trace obtained from Coq as Python data structures,
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: ac86b584b26c33bf99f90e251776c00a2932e3a77f4fb98972ec694ed0a95516
---

# GamePad: A Machine-Learning Environment for Coq Theorem Proving

GamePad modifies Coq's tactic interpreter to record intermediate proof states, exposes proof trees, steps, and intermediate- and kernel-level expressions as Python data structures, and provides an interactive proof-generation interface while leaving the proof checker unchanged; its models embed expression-tree structure and variable scope, with embedding sharing and dynamic batching reducing computational overhead. In a simple algebraic-rewriting experiment trained on 400 theorems and tested on 50 independent expressions, single-step tactic prediction reaches 95% accuracy, but greedy generation without backtracking completes only 14 proofs; all 50 are completed only when a deterministic program repairs failed steps, averaging one repair per proof. Experiments on real proofs extract 1,602 lemmas and 83,478 proof states from the Feit–Thompson formalization and split them 8:1:1 by lemma to avoid overly optimistic evaluation from correlated states within a proof; the kernel-level TreeLSTM achieves 68.44% accuracy on remaining-step bins and 60.63% on tactic classes, outperforming constant and SVM baselines, but these classification results do not demonstrate automatic completion of the theorem's proof.

## Practical use

The work provides a reference for constructing Coq proof-trace datasets and comparing structured state representations and tactic-prediction models. The gap between single-step accuracy and complete-proof success offers a concrete example for designing end-to-end evaluations.

## Evidence and limitations

End-to-end generation is tested only on a manually designed, simple rewriting task without backtracking. Real-proof experiments primarily evaluate classification, argument prediction covers only local-context identifiers, and the system does not synthesize arbitrary Coq terms or new propositions needed by have; reinforcement learning and more complex search remain future directions.

[Source](https://arxiv.org/pdf/1806.00608)
