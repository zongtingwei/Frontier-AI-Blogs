# CLIP: Connecting text and images

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-01-05

OpenAI's blog introduces CLIP (Contrastive Language-Image Pre-training), trained on internet image-text pairs with a contrastive objective: selecting the matching caption from 32,768 randomly sampled texts for a given image. The model applies zero-shot to over 30 datasets (fine-grained classification, geolocation, video action recognition, OCR), matches ResNet-50 performance on ImageNet zero-shot without using its 1.28M labeled samples, and narrows the robustness gap by up to 75%. The blog reports weaknesses in counting, fine-grained classification (car models, flower varieties), and MNIST digits (only 88% accuracy), sensitivity to prompt wording, plus discussion of bias from category design and privacy risks around celebrity recognition.

## Practical use

Readers learn CLIP's training objective, algorithmic efficiency (the contrastive objective is roughly 4-10x more efficient than image-to-caption methods on zero-shot ImageNet, with Vision Transformer adding 3x compute efficiency), zero-shot usage, and known limitations and bias risks - useful for assessing the capability boundaries of image-text pretrained models.

## Evidence and limitations

The content is OpenAI's self-reported model evaluation results, not an independent reproduction; the blog explicitly lists failure cases (abstract tasks, very fine-grained classification, out-of-distribution images), and celebrity recognition performance falls below production-grade models. Data is current as of the blog's publication and does not reflect later versions.

[Source](https://openai.com/index/clip)
