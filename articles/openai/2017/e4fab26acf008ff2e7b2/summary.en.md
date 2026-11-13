---
article_id: e4fab26acf008ff2e7b2
source_content_hash: 078fb7fab3a8dbda548cb4892443e6347e320a0257f4b9a4a297c2f57612ebb0
source_summary_hash: 6efca3b1c6d62c3d5a24b7540f8264815c582e44650f0cac8a09748040ab4208
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We apply our model to modeling natural images in the CIFAR-10 data
  set.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 428939f38cb1ffa96bed9523aab5ae10204545428b6c1dd504030365f5d488b1
---

# PixelCNN++: Discretized Logistic Mixture Likelihood and Multiscale Image Generation Improvements

PixelCNN++ replaces each color channel's 256-way softmax with a discretized logistic mixture distribution that explicitly computes the probability of continuous intensities falling into pixel bins after rounding, conditions on complete preceding pixels, and uses simpler dependencies among the current pixel's channels; downsampling, upsampling, cross-layer skip connections, and dropout support multiscale modeling, optimization, and generalization. On unconditional CIFAR-10 generation, test negative log-likelihood reaches 2.92 bits per subpixel, compared with the listed Gated PixelCNN at 3.03 and PixelRNN at 3.00, while the class-conditional version reaches 2.94 and is reported to be harder to regularize against overfitting; a small-receptive-field model reaches 3.03 but generates samples lacking global structure, showing that likelihood and visual quality are not equivalent. Ablations yield a 3.11-bit variational bound with continuous dequantization, training failure without additional skip connections, and overfitting without dropout, with training scores below 2.0 but final test scores above 6.0; these findings support the modifications within the tested architecture without establishing effectiveness across all PixelCNN variants.

## Practical use

The work provides implementation guidance for output distributions, multiscale connections, and regularization in autoregressive models of discrete images. Its small-receptive-field results and ablations also inform evaluations that jointly examine likelihood, generalization gaps, and global structure in generated images.

## Evidence and limitations

The main empirical evidence comes from CIFAR-10, and the supplied version is marked as under review for ICLR 2017. The softmax ablation uses the authors' own parameterization, so training-speed advantages cannot be directly generalized to the original PixelCNN; the continuous model's 3.11 is a variational bound rather than the discrete model's exact likelihood metric, and perceptual quality is discussed mainly through displayed samples.

[Source](https://arxiv.org/pdf/1701.05517)
