---
article_id: 33f2fe35c0fb5e4c4c9a
source_content_hash: 6e5781fa3ecfc91cd716abfe359b6a3a928b53a3a74d2da8ab6c6f443035a262
source_summary_hash: ddb6b1fcfabd6a1f2ae42e47517e76e851e7d1dc3e4a25e3f92661feea137bec
generated_at: '2026-11-16T15:51:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: allows layers or modules to be trained without update locking
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: d1d1bb7c84b2d91b1a1fcc3738ca5bdb4dd5577b84b483f69885f73f818f6851
---

# Understanding Synthetic Gradients and Decoupled Neural Interfaces (DNI): Theoretical Analysis and Convergence Study

This report systematically analyzes how Synthetic Gradients (SG) and Decoupled Neural Interfaces (DNI) work. SG uses learnable local modules (e.g., a linear model SG(h,y)=hA+yB+C) to approximate true error gradients, letting network layers update without waiting for full forward and backward passes, enabling update-locked-free asynchronous training. Theoretically, the report shows SG preserves critical points of the original optimization problem where SG can exactly represent the gradient, but introduces new critical points, and provides the first convergence proofs: the system converges when SG error is small enough, deep linear models under MSE converge to critical points of the original problem, and linear regression converges to the global optimum under certain learning rates. Experiments on synthetic data and MNIST (relu networks with up to 50 hidden layers) show SG models are functionally comparable to backpropagation and converge faster, but Representation Dissimilarity Matrices and per-layer norm analysis reveal that layer representations are substantially altered. The report also unifies SG with Feedback Alignment, Direct Feedback Alignment, and Kickback under a "colluding networks" framework, noting only SG enables fully unlocked training, and proves Kickback is equivalent to DFA with A=1.

## Practical use

Helps researchers understand the theoretical guarantees and risks of unlocked training with SG/DNI: which critical points are preserved, when convergence holds, and why trained model representations differ from backpropagation; the unified framework enables comparison of FA, DFA, Kickback and other alternative gradient methods; in practice it suggests choosing the SG structure based on the loss function (linear SG for MSE, sigmoid added for log loss).

## Evidence and limitations

Convergence proofs cover only restricted classes—linear and deep linear models under MSE—with nonlinear cases left as future work; experiments are limited to synthetic data and MNIST feedforward networks, without recurrent networks or larger-scale tasks. SG introduces new critical points, and in practice a restricted SG hypothesis space may cause premature convergence to spurious solutions.

[Source](https://arxiv.org/pdf/1703.00522)
