# PixelCNN++: Discretized Logistic Mixture Likelihood and Multiscale Image Generation Improvements

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/29b8572b2458ec6dc06db60512893a7566ef4d26ef758b474d1323e4dfb3146a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-01-19

PixelCNN++ replaces each color channel's 256-way softmax with a discretized logistic mixture distribution that explicitly computes the probability of continuous intensities falling into pixel bins after rounding, conditions on complete preceding pixels, and uses simpler dependencies among the current pixel's channels; downsampling, upsampling, cross-layer skip connections, and dropout support multiscale modeling, optimization, and generalization. On unconditional CIFAR-10 generation, test negative log-likelihood reaches 2.92 bits per subpixel, compared with the listed Gated PixelCNN at 3.03 and PixelRNN at 3.00, while the class-conditional version reaches 2.94 and is reported to be harder to regularize against overfitting; a small-receptive-field model reaches 3.03 but generates samples lacking global structure, showing that likelihood and visual quality are not equivalent. Ablations yield a 3.11-bit variational bound with continuous dequantization, training failure without additional skip connections, and overfitting without dropout, with training scores below 2.0 but final test scores above 6.0; these findings support the modifications within the tested architecture without establishing effectiveness across all PixelCNN variants.

## Practical use

The work provides implementation guidance for output distributions, multiscale connections, and regularization in autoregressive models of discrete images. Its small-receptive-field results and ablations also inform evaluations that jointly examine likelihood, generalization gaps, and global structure in generated images.

## Evidence and limitations

The main empirical evidence comes from CIFAR-10, and the supplied version is marked as under review for ICLR 2017. The softmax ablation uses the authors' own parameterization, so training-speed advantages cannot be directly generalized to the original PixelCNN; the continuous model's 3.11 is a variational bound rather than the discrete model's exact likelihood metric, and perceptual quality is discussed mainly through displayed samples.

[Source](https://arxiv.org/pdf/1701.05517)
