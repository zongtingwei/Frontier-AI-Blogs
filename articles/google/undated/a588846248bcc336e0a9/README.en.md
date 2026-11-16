# A Neural Representation of Sketch Drawings

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/fef6d6aa6b653df28f804c5a69c099cdfd45d6a39fd883ad039d4b4dda42fa24.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This report introduces sketch-rnn, a recurrent network based on a Sequence-to-Sequence variational autoencoder (VAE) that generates and reconstructs vector sketches of common objects as stroke-action sequences (pen offsets Δx, Δy plus three-state pen-down/up/end). The bidirectional LSTM encoder and HyperLSTM-based autoregressive decoder model coordinate offsets with a Gaussian mixture model and pen states with categorical distributions, trained on the QuickDraw dataset (initially 75 classes, 70K train / 2.5K validation / 2.5K test per class, strokes simplified with Ramer–Douglas–Peucker to under 200 points). The authors propose more robust training: padding all sequences to a max length Nmax and learning when to stop via an overall-normalized loss instead of hand-tuned stroke-event weights (e.g., 1, 10, 100), plus KL annealing and free bits (KLmin). Experiments cover conditional/unconditional generation, latent interpolation, stroke analogy arithmetic (e.g., cat-head vector minus pig-body yields a full cat), and completing unfinished sketches; the model uses a 512-node encoder, 2048-node decoder, M=20 mixture components, and a 128-dim latent vector, trained with Adam and data augmentation. The report also analyzes the wKL weight tradeoff between reconstruction loss LR and KL loss LKL, finding models trained with higher wKL produce more coherent sketches during interpolation and when removing inconsistent features.

## Practical use

Useful for understanding early generative modeling of vector images: the five-element pen-state data format, GMM decoder design, KL annealing and free bits tricks, temperature τ for sampling randomness, and latent-vector uses like interpolation, analogy operations, and sketch completion. The QuickDraw dataset and open-source implementation are released for reproduction and follow-up vector-generation research.

## Evidence and limitations

The report notes limits: models handle at most about 300 data points per sketch on single-class data; complex categories like mermaids and lobsters reconstruct poorly, and outputs tend toward smooth, averaged circular strokes resembling VAE blur on pixel images; the 75-class unconditional model is incoherent and even a four-class model occasionally mixes features. Qualitative results rely on author-shown examples without human evaluation or quantitative comparison to pixel-based generative models, and findings reflect the 2017-era setup.

[Source](https://arxiv.org/pdf/1704.03477)
