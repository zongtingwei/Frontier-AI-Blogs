# SAM: Scaling Memory-Augmented Neural Networks with Sparse Reads and Writes

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c18dfa7f26622ab3ec7b1015a45fc5c010cc638ae6092a55e36475ad4e97c0c2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces Sparse Access Memory (SAM), a memory-augmented neural network that restricts NTM-style external memory reads and writes to sparse subsets. Reads keep only the K (typically 4 or 8) highest-weight locations via approximate nearest-neighbor indexing (FLANN random k-d trees or LSH) for O(log N) content addressing; writes target previously read or least-recently-used slots, caching only sparse per-step modifications and rolling back memory during backprop, yielding O(1) space and O(log N) time per step with a single-layer LSTM controller. With 1M memory slots SAM is over 1000x faster than NTM (1600x with k-d trees), and at 64K slots NTM uses 29 GiB versus SAM's 7.8 MiB. SAM matches or exceeds dense models' data efficiency on the three NTM algorithmic tasks (copy, associative recall, prioritized sorting); trained with an exponential curriculum it performs BPTT over 4000+ steps with millions of slots and, after training on length 10000, generalizes to 200000-length associative recall sequences. On Omniglot one-shot classification SAM outperforms other models with larger memory (<0.2 error at 100 characters). The report also presents a sparse DNC (SDNC), roughly 440x faster and 240x more memory-efficient than DNC at 2000 slots, solving all but one of the 20 Babi tasks with unsupervised memory access—at the time the best reported result (best-run average error 2.9%).

## Practical use

Shows how sparse access and efficient data structures (ANN indexes, CSR sparse format, circular linked lists) scale differentiable external memory to hundreds of thousands of slots and thousands of time steps; useful as a reference for designing scalable memory architectures or reproducing SAM/SDNC baselines, with appendices covering complexity proofs, training hyperparameters, and full Babi result tables.

## Evidence and limitations

Experiments focus on synthetic algorithmic tasks, Babi toy question answering, and Omniglot one-shot classification, with no real applications like language modeling or machine translation. The SDNC temporal linkage matrix receives no gradients, evaluations used 2016-era hardware and Torch7, and the best Babi result came from the best of 15 runs selected on the validation set, with high variance.

[Source](https://arxiv.org/pdf/1610.09027)
