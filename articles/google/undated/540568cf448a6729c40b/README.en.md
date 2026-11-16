# Towards Conceptual Compression (Convolutional DRAW, NIPS 2016 technical report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/230bd306b40fcaa6a2af628698eed35d3bd5b8407ac58e6606c8f44ef59c33d3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces convolutional DRAW, a fully convolutional recurrent latent-variable generative model using LSTM encoder/decoder and a canvas variable to progressively reconstruct images while sampling latents over multiple time steps. It was trained and evaluated on Omniglot, Cifar-10, and ImageNet (the van den Oord et al. 2016 version), with likelihood lower bounds of <3.58 bits/dim on Cifar-10 (Pixel RNN: 3.00), <92.0 nats on Omniglot, and <4.40 bits/dim on 32x32 ImageNet. Information content, measured as KL divergence between prior and approximate posterior, shows high-level latents first capture global conceptual information while lower levels later encode details, giving natural hierarchical organization. Compression uses arithmetic coding of discretized latents or bits-back coding; lossy compression stores only the high-level latents from the first few time steps and generates the rest from the prior. The report claims better quality than JPEG and JPEG2000 at detectable-distortion compression rates (comparing by concatenating 100 32x32 thumbnails, a setting the report acknowledges is unfavorable to itself).

## Practical use

Shows how recurrent latent-variable models naturally stratify image information (global structure first, details later) and provides concrete methods for rate-adjustable lossy compression with VAEs (beta-scaling input costs, choosing which time-step latents to store). The likelihood comparison table and qualitative compression comparisons are useful references for 2016-era generative modeling and neural compression baselines.

## Evidence and limitations

Likelihoods are variational lower bounds, not exact likelihoods; compression quality comparisons are qualitative, hand-picked best networks per compression rate, not systematic quantitative metrics. Main experiments use single-layer models and small 32x32 images, the JPEG comparison setup is unusual, and cost spikes during training occasionally required parameter rollback, indicating limited training stability.

[Source](https://proceedings.neurips.cc/paper_files/paper/2016/file/4abe17a1c80cbdd2aa241b70840879de-Paper.pdf)
