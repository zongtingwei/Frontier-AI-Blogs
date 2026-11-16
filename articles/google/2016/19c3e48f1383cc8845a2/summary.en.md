---
article_id: 19c3e48f1383cc8845a2
source_content_hash: cf1db609e83a62f48f458f51b092a20c50501fc941a7b8b3fb534419ebe0bb30
source_summary_hash: 16c69d851aa41eb116ff8fb8af1dfd5e87efc2b6b616674d215ad7da6a076306
generated_at: '2026-11-16T15:51:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we use two stacks of CNNs to deal with “blind spots” in the receptive
  field
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 1ff0e22cf75706298fb243d639bfda4111120c158485d2cc3f6cc19e36f82fe9
---

# Conditional Image Generation with PixelCNN Decoders

The report presents Gated PixelCNN, a conditional autoregressive image generation model based on PixelCNN. It replaces inter-layer ReLUs with gated activation units y = tanh(Wk,f ∗ x) · σ(Wk,g ∗ x) and uses a dual-stack structure (a horizontal stack for the current row and a vertical stack for rows above) to remove the blind spots caused by masked convolutions; the conditional version adds a bias from a latent vector h (one-hot class labels or convnet-derived face embeddings) to each layer. Training used 32 GPUs with a total batch size of 128 for 200K synchronized updates, with the ImageNet model having 20 layers, 384 hidden units per layer, and 5×5 filters. Results: CIFAR-10 test NLL of 3.03 bits/dim (PixelCNN 3.14, PixelRNN 3.00); ImageNet 32x32 of 3.83 and 64x64 of 3.57, both beating PixelRNN with less than half the training time (60 hours on 32 GPUs). Applications include diverse class-conditional ImageNet generation, generating new portraits of unseen people in different poses and lighting conditioned on triplet-loss face embeddings, and a Conditional PixelCNN autoencoder decoder whose 10/100-dimensional bottleneck representations yield diverse rather than pixel-wise reproducing reconstructions. Class conditioning improves visual quality substantially but log-likelihood only marginally.

## Practical use

Useful as a methodological reference for autoregressive image generation, covering gated activations, dual-stack blind-spot removal, concrete bits/dim comparisons on CIFAR-10 and ImageNet, training details, and three conditional modeling setups (class-conditional, face-embedding conditional, PixelCNN autoencoder).

## Evidence and limitations

Results are 2016-reported log-likelihoods and sample visual quality on CIFAR-10 and 32x32/64x64 ImageNet, i.e., data as reported at the time; class conditioning gives limited NLL gains. Face generation used automatically cropped, variable-quality Flickr portraits, and conditional and face reconstruction results are self-reported generated samples without independent downstream evaluation; VAE decoder combination and image captioning are only proposed as future work.

[Source](https://arxiv.org/pdf/1606.05328)
