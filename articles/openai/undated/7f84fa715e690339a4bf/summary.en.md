---
article_id: 7f84fa715e690339a4bf
source_content_hash: 03c777ce5d2a98ec5d2cdfcfd17ed52f20536497383f17f726f69aa3cb3070ea
source_summary_hash: 5d5e11d2ca4fd63da7ace1718ddf3ef940872a2edbc2e6195cbcfa0767440bee
generated_at: '2026-11-13T15:53:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In this section, we describe a new first-order gradient-based meta-learning
  algorithm called Reptile.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 26f4dba3bfc3fd02ad6e72f6cde590bca964271981b8f8be82763f0f957007cf
---

# First-Order Meta-Learning: Reptile's Method, Theory, and Few-Shot Evaluation

The report studies learning network initializations that adapt quickly to new tasks using only first-order derivatives and introduces Reptile, which repeatedly samples a task, performs multiple within-task SGD or Adam steps, and moves the initialization toward the resulting weights without FOMAML's explicit per-task training/test split; a single step is equivalent to joint training, whereas multiple steps produce different learning effects. Taylor expansions show that Reptile, FOMAML, and MAML updates contain terms that reduce average loss and align gradients across minibatches from the same task, with alignment explaining within-task generalization, although the approximation requires the product of step size and update count to be sufficiently small, and an alternative interpretation based on approaching each task's set of optimal solutions is only informal. Experiments cover sine-wave regression, Omniglot, and Mini-ImageNet, where Reptile achieved 49.97% one-shot and 65.99% five-shot accuracy in transductive five-way classification, versus 47.07% and 62.74% without transduction; sharing information through test-time batch normalization improved scores, overlap between FOMAML's final and preceding batches substantially hurt performance, and reinforcement learning attempts had not produced positive results.

## Practical use

Reptile provides a simple first-order meta-learning baseline and uses gradient alignment to explain the role of multiple within-task training steps. The findings guide checks of inner-loop batch splits, update counts, and test-time batch normalization to avoid mistaking evaluation-protocol differences for algorithmic advantages.

## Evidence and limitations

The main evidence comes from two few-shot image-classification benchmarks and a toy regression task, so it does not establish broad superiority; some MAML results are drawn from prior work, and Reptile experiments use three random seeds. The theoretical expansion requires small step sizes, the optimal-solution-set interpretation is not a rigorous convergence proof, and substantial gaps remain between training and test errors.

[Source](https://arxiv.org/pdf/1803.02999)
