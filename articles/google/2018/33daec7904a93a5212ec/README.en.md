# SCAN: Learning Hierarchical Compositional Visual Concepts

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/6724f38c635ebb8a9d8e82390a17cc178b13e501d23c5bcc017ef10f8591c3e7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-06-06

This ICLR 2018 conference paper (technical report) presents SCAN (Symbol-Concept Association Network). It first uses a β-VAE (β=53, with an L2 loss on DAE feature space for the reconstruction term) to learn disentangled visual primitives unsupervised, then associates concepts with a small number of symbol-image pairs by defining each concept as a set of probability distributions over relevant primitives, with irrelevant primitives defaulting to unit Gaussian priors for sample diversity. On DeepMind Lab data, SCAN is trained on 133 concepts sampled from 18883 possible ones (10 visual examples per concept), and an AND, IN COMMON, and IGNORE recombination module is trained with 10 instructions per operator and 20 visual examples per instruction. Quantitative accuracy/diversity evaluations show SCAN beats SCANR, SCANU, JMVAE, and TrELBO baselines on training symbols (accuracy 0.82), test symbols (0.79), and test operators (0.79), and it is the only model able to generalize with recombination operators to 50 new test concepts; the report states each concept can be learned from as few as 5 symbol-image pairs. In CelebA experiments using all 40 attributes, SCAN outperforms JMVAE and TrELBO and learns directions of continuous attribute variation, but also reproduces implicit biases in the dataset (e.g., associating "attractive" with young white women).

## Practical use

Useful for understanding sample-efficient symbol-concept association, bidirectional inference (sym2img/img2sym), and symbol-instruction-driven concept recombination on top of disentangled visual representations. The report provides a formal concept definition, ablation baselines (SCANR/SCANU), and an accuracy/diversity evaluation protocol that can be reused in multimodal representation learning and disentanglement research.

## Evidence and limitations

Main experiments use DeepMind Lab synthetic scenes and dSprites, where visual factors are controlled object/wall/floor colors; CelebA attribute labels are noisy and some attributes are visually irrelevant, making it an adversarial setting. The model depends on the β-VAE prior yielding disentangled representations—SCANU experiments show concept learning fails when representations are entangled—and generated-sample quality is assessed via qualitative examples and a 99%-accuracy classifier, with reported sampling confusions (e.g., a suitcase generated as a popsicle). Claims of broader applications such as reinforcement learning and classification are stated as author outlook, not experimentally verified.

[Source](https://arxiv.org/pdf/1707.03389)
