# Attend, Infer, Repeat: Fast Scene Understanding with Generative Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/86c6bb64591845dfad089bc58b7413f60872d9e2adb69aa861626ef7b37e1945.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The AIR framework uses recurrent neural networks to perform amortized variational inference over structured image models: at each step it attends to and explains one object, outputting presence (zpres), appearance/category (zwhat), and position (zwhere) variables, deciding itself how many inference steps to take. Continuous variables are trained with the reparameterization trick and discrete variables with likelihood-ratio estimators plus neural baselines. Experiments show unsupervised counting, localization, and classification of digits on multi-MNIST (0–2 digits per image, 50×50), stroke-like decomposition on Omniglot, parsing of overlapping sprites, and the DAIR variant (using a partial-reconstruction-error canvas) outperforming AIR and DRAW on digit count extrapolation (0,1,2→3) and interpolation (0,1,3→2), with DRAW sometimes learning to ignore a digit. In 3D experiments using a fully specified MuJoCo renderer (finite-difference gradients), AIR unsupervisedly infers object count, category, and pose, beating a fully supervised baseline on reconstruction and counting in tabletop scenes with repeated tableware. Inference is fast: ~5.6 ms per image on MNIST (GPU) and ~8 ms per 3D scene (CPU), faster than real time.

## Practical use

A classic reference for unsupervised multi-object decomposition and variable-length latent variational inference, with full AIR/DAIR model structure, gradient estimation methods, 3D renderer inference details (Section I), and speed data (Section J), useful for reproducing or designing amortized inference or 'vision as inverse graphics' systems.

## Evidence and limitations

Experiments are limited to synthetic settings (multi-digit MNIST, Omniglot, sprites, tabletop tableware) with caps on object counts (e.g., N=3; max 2 digits on MNIST); transfer to real scenes relies on color and scale perturbations, and the report acknowledges robust transfer remains hard. Rotation angles are hard to estimate accurately in 3D due to downsampling and blur, and the model assumes scenes decompose into objects, with reconstruction loss usage and natural image diversity noted as open challenges.

[Source](https://arxiv.org/pdf/1603.08575)
