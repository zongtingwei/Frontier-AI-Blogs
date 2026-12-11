---
article_id: d46ff01d5c8d30a8b59a
source_content_hash: ce72ae5a5b6b7f8650ff36ed1dcfa4d312650240bba538797e9649a9fdffd0ae
source_summary_hash: 3fcec696b8b2cbcdec9f2dba76326b0479323a3ffe7faa473af1569904d10707
generated_at: '2026-12-11T03:02:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the same exact model trained on pixel sequences can generate coherent
  image
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:28+00:00'
  input_hash: 8d99d0cded755a9764039ca8d5103592a4896b1619b48b53531007c6d24afdcb
---

# Image GPT (iGPT): Unsupervised image feature learning with GPT-2 architecture over raw pixel sequences

OpenAI's blog introduces iGPT, applying the GPT-2 sequence transformer directly to images unrolled into pixel sequences, without convolutions or 2D positional encodings. The model generates coherent image completions and samples, and its features perform strongly on classification benchmarks: iGPT-L linear probing reaches 96.3 on CIFAR-10, 82.8 on CIFAR-100, and 95.5 on STL-10, beating unsupervised methods like SimCLR; on ImageNet, iGPT-XL achieves 72.0% top-1 with 15,360 features, still behind SimCLR's 76.5%. The blog also reports a positive correlation between generation quality and classification accuracy, and discusses semi-supervised low-data CIFAR-10 performance and bias risks.

## Practical use

Useful for understanding the generality of sequence transformers in unsupervised/self-supervised representation learning and the evidence linking generation quality to feature quality; a reference for trading handcrafted domain design for compute when prior knowledge in a new domain is lacking.

## Evidence and limitations

The method is computationally expensive: iGPT-L training requires roughly 2,500 V100-days versus about 70 for similarly performing MoCo; models train only at low resolutions of 32x32, 48x48, and 64x64, convolution-based methods remain more accurate in vision, and the blog explicitly notes these representations were not yet suited for practical vision applications. Generative models may inherit training-data biases, and results are experimental reports from the blog's publication time—accuracy on classification datasets does not equal real-world performance.

[Source](https://openai.com/index/image-gpt)
