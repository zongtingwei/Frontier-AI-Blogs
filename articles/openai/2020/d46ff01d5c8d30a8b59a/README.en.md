# Image GPT (iGPT): Unsupervised image feature learning with the GPT-2 sequence transformer

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-17

OpenAI applied the GPT-2 architecture directly to pixel sequences to train the iGPT series (iGPT-S/M/L with 76M, 455M, and 1.4B parameters, and iGPT-XL with 6.8B), using 32x32, 48x48, and 64x64 low-resolution ImageNet inputs with a 9-bit color palette. Linear probes exceeded methods like SimCLR on CIFAR-10 (96.3), CIFAR-100 (82.8), and STL-10 (95.5), while on ImageNet iGPT-XL reached 72.0%, below SimCLR's 76.5%. The blog also found that generation quality correlates with classification feature quality, and that the best features lie in the middle layers of the network.

## Practical use

Useful as evidence that language sequence transformers can transfer directly to the image domain, and for understanding the link between generative modeling and unsupervised feature quality; the result tables allow comparison with contemporaneous self-supervised methods such as SimCLR, MoCo, and AMDIM.

## Evidence and limitations

The method is extremely compute-intensive: iGPT-L required about 2500 V100 days versus roughly 70 for similarly performing MoCo, and it uses only low-resolution inputs with far more parameters than comparison methods. The blog itself describes the work as a proof of concept not suited to practical vision applications at the time; accuracies are self-reported official evaluation results, and the blog warns that generative models may inherit harmful biases from training data (e.g., gender stereotypes).

[Source](https://openai.com/index/image-gpt)
