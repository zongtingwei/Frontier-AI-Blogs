# Adversarial Examples in the Physical World: ICLR 2017 Workshop Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/0d473a870b4b5e2db806cdf17034ce8b9847de9932bdd89cea96249a0ff2ffbc.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-02-11

Written by Alexey Kurakin, Ian Goodfellow, and Samy Bengio, this report provides the first systematic verification that adversarial examples remain effective in physical settings, comparing a single-step fast method, the proposed basic iterative method with step size α=1 and min(ε+4, 1.25ε) iterations, and an iterative least-likely-class method targeting the class assigned the lowest probability by the network on a pretrained ImageNet Inception v3 classifier; across 50,000 ImageNet validation images, the fast method roughly halves top-1 accuracy at small ε, iterative methods use subtler perturbations, and the least-likely-class method disrupts correct classification for most images even at small ε. Physical experiments print clean and adversarial images on a Ricoh MP C5503 at 600 dpi, photograph them with a Nexus 5x, and automatically crop them using QR codes before reclassification: in the average case, the fast method at ε=16 produces top-1 misclassification for about two-thirds of images and top-5 misclassification for about one-third, while in the preselected case, retaining only examples confidently misclassified in digital form, the iterative least-likely-class method at ε=2 reaches a photographic top-1 misclassification rate of 93.1%; fast-method examples withstand photographic transformations best, iterative attacks are more easily disrupted, and no camera-specific attack modifications are required. Additional tests examine brightness, contrast, Gaussian blur, Gaussian noise, and JPEG encoding: brightness and contrast disrupt fewer than 5% of attacks from the fast and basic iterative methods, whereas blur, noise, and JPEG encoding can disrupt 80%–90% of iterative attacks, although none eliminates all adversarial examples; a black-box demonstration also shows printed adversarial images fooling a TensorFlow camera demo application using a different model from the one used to generate them.

## Practical use

The report provides evidence and an experimental framework for physical adversarial attacks, including the definition of attack destruction rate, the distinction between average-case and preselected threat models, and the trade-off between attack strength and robustness. Its basic iterative and least-likely-class methods became common baselines in subsequent adversarial robustness research.

## Evidence and limitations

Experiments assume white-box access to model architecture and parameters, with only a simple transfer-based black-box demonstration rather than a systematic evaluation; photographs were taken under normal indoor lighting with the camera approximately facing the paper, without testing extreme angles or lighting. Results concern one Inception v3 model and printed images, with no explicit modeling of camera transformations, and the report describes the measured success rates as a lower bound for more specialized attacks.

[Source](https://arxiv.org/pdf/1607.02533)
