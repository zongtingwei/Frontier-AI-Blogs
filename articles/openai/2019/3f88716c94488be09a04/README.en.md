# Transfer of Adversarial Robustness Between Perturbation Types

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/5dd7df4bb22b24df1898c1e803409134fcca5220e1a75510b0ad474a219445de.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-05-03

The report trains ResNet-50 on 224 × 224 images from a 100-class ImageNet subset and systematically examines robustness transfer across five perturbation types—L∞, L2, L1, JPEG, and elastic deformation—and 32 attack configurations, adversarially training separately at different types and strengths before cross-evaluating all configurations with more optimization steps than used during training. Defenses against elastic deformation transfer poorly to other types, and stronger training deformations improve resistance to stronger same-type perturbations but can reduce accuracy against other attacks; at the selected corresponding strengths, L2 training achieves slightly lower accuracy against L∞ attacks but higher accuracy against the remaining types, providing limited evidence of an advantage over commonly used L∞ training. By deliberately truncating perturbation-strength ranges, the report shows how evaluation settings can distort apparent attack strength and transferability, recommending multiple perturbation types and comparable ranges from weak to strong rather than judging general robustness at a single strength, while restricting its conclusions to the tested data, model, and targeted attacks.

## Practical use

The study informs cross-evaluation matrices for image-classification defenses, including checks for same-type gains, cross-type degradation, and biases caused by perturbation-strength selection. It also provides an experimental reference for comparing L2 and L∞ adversarial training.

## Evidence and limitations

Experiments cover only one ImageNet subset, ResNet-50, and five perturbation types, using targeted attacks with randomly selected incorrect target classes, so they do not establish comprehensive real-world safety. The authors are also uncertain whether elastic-deformation optimization is sufficiently solved, and the relative advantage of L2 training is not a universal guarantee.

[Source](https://arxiv.org/pdf/1905.01034)
