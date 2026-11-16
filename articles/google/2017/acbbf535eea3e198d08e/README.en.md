# Variational Memory Addressing in Generative Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/cc74d9d6451e5d31d21236751ab9ccd64190351d55c0245939426a62c8b6a1c8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-09-21

This DeepMind technical report interprets memory reads with stochastic addressing in generative models as a conditional mixture: a discrete address variable a selects an entry m_a from memory buffer M, which serves as context for a continuous latent variable z in a conditional VAE. The addressing process is trained via variational inference, optimizing a multi-sample variational lower bound with VIMCO so that target information guides memory lookup; similarity is computed as inner products of MLP embeddings, supporting O(|M||B||e|) batched computation, with training using K=4 posterior samples and minibatch size 32. Experiments show the model converges to NLL close to the optimal lookup table (log|M|) on MNIST train-on-recall and still works when memory is expanded to 2048 entries at test time; on Omniglot generative few-shot learning it reaches 68.8 nats, beating an unconditional VAE (90.8) and a soft-attention baseline (73.4), which degrades quickly with more distractor classes while this method stays near the theoretical optimum at 144 classes and |M| >= 2500; KL(q(a|x)||p(a)) can monitor memory usage. Applying the model directly also yields discriminative few-shot classification (e.g., 91% for 5-way 1-shot, 77% for 20-way 1-shot) without retraining.

## Practical use

Provides a concrete method for variational training of discrete addressing in memory-augmented generative models (VIMCO gradient estimation, embedding-based similarity, KL-decomposition monitoring), useful for designing generative few-shot learning or mixture-prior models with large memory slots, with quantitative soft-attention baselines and memory-scaling results.

## Evidence and limitations

Results rest on 2017 MNIST/Omniglot image experiments with deliberately simple architectures (no autoregressive connections or IAF); the train-on-recall task sometimes fails to converge for |M| > 512. Discriminative few-shot classification was not the report's main goal and those accuracies are indirect model estimates, and the report does not study other discrete gradient estimators such as NVIL or Gumbel-max.

[Source](https://arxiv.org/pdf/1709.07116)
