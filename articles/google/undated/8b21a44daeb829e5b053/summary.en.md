---
article_id: 8b21a44daeb829e5b053
source_content_hash: 18a84400dec65ed1839c399702254e688e1606c65b8c3ac4fc762e94601bebd8
source_summary_hash: 1ff8cad3b726a028464a9ddb0ca61e515cbcd3f29b776560873bac0fd8ab7d31
generated_at: '2026-11-16T15:51:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sparse Access Memory (SAM), that retains the representational power
  of the original approaches whilst training efficiently with very large memories
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: b0513e50312846b1322385b2ac566cc2285a2a0c587ef370b4694c7a3938ec49
---

# SAM: Scaling Memory-Augmented Neural Networks with Sparse Reads and Writes

The report introduces Sparse Access Memory (SAM), a memory-augmented neural network that restricts NTM-style external memory reads and writes to sparse subsets. Reads keep only the K (typically 4 or 8) highest-weight locations via approximate nearest-neighbor indexing (FLANN random k-d trees or LSH) for O(log N) content addressing; writes target previously read or least-recently-used slots, caching only sparse per-step modifications and rolling back memory during backprop, yielding O(1) space and O(log N) time per step with a single-layer LSTM controller. With 1M memory slots SAM is over 1000x faster than NTM (1600x with k-d trees), and at 64K slots NTM uses 29 GiB versus SAM's 7.8 MiB. SAM matches or exceeds dense models' data efficiency on the three NTM algorithmic tasks (copy, associative recall, prioritized sorting); trained with an exponential curriculum it performs BPTT over 4000+ steps with millions of slots and, after training on length 10000, generalizes to 200000-length associative recall sequences. On Omniglot one-shot classification SAM outperforms other models with larger memory (<0.2 error at 100 characters). The report also presents a sparse DNC (SDNC), roughly 440x faster and 240x more memory-efficient than DNC at 2000 slots, solving all but one of the 20 Babi tasks with unsupervised memory access—at the time the best reported result (best-run average error 2.9%).

## Practical use

Shows how sparse access and efficient data structures (ANN indexes, CSR sparse format, circular linked lists) scale differentiable external memory to hundreds of thousands of slots and thousands of time steps; useful as a reference for designing scalable memory architectures or reproducing SAM/SDNC baselines, with appendices covering complexity proofs, training hyperparameters, and full Babi result tables.

## Evidence and limitations

Experiments focus on synthetic algorithmic tasks, Babi toy question answering, and Omniglot one-shot classification, with no real applications like language modeling or machine translation. The SDNC temporal linkage matrix receives no gradients, evaluations used 2016-era hardware and Torch7, and the best Babi result came from the best of 15 runs selected on the validation set, with high variance.

[Source](https://arxiv.org/pdf/1610.09027)
