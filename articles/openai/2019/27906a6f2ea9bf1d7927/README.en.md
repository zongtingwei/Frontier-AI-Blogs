# Deep Double Descent: Where Bigger Models and More Data Hurt

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/9261e770663677bf7a32a12d994b950ed4f54c918c5db93aa450f8167f04278f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-12-04

This report systematically studies the double descent phenomenon in deep learning, where test error first rises and then falls as model size grows. Using ResNet18, 5-layer CNNs, and Transformers on CIFAR-10/100, IWSLT'14, and WMT'14, it demonstrates double descent across three dimensions: model size, training epochs, and sample count. It introduces effective model complexity (EMC, the maximum number of samples a training procedure can fit to near-zero training error) to unify these observations: a test error peak occurs when EMC is near the sample count (the critically parameterized regime), and adding samples shifts the peak rightward, so in some settings increasing data 4.5x worsened test performance. Experiments covered SGD, Adam, data augmentation, and label noise levels; double descent is most pronounced with label noise but peaks also appear without noise (e.g., ResNet and CNN on CIFAR-100, IWSLT'14 Transformer). Training long enough can correct overfitting, optimal early stopping removes most double descent, and ensembles help most in the critical regime.

## Practical use

Helps ML practitioners understand the non-monotonic relationship between model size, training duration, and data volume: near the critically parameterized regime, small changes to the model or training procedure can unexpectedly hurt test performance, early stopping is not always optimal (test error may fall again), and ensembles should be preferred in the critical regime. It also serves as an empirical reference for when the 'more data is always better' heuristic fails.

## Evidence and limitations

The conclusions rest on experimental evidence and a hypothesis (generalized double descent hypothesis); the authors provide no formal definition of 'sufficiently smaller/larger' than the critical regime, use ε=0.1 as a heuristic, and the mechanism is not fully understood. Experiments are limited to the tested datasets, architectures, and optimizers; 'more data hurts' mainly occurs when training to completion without optimal early stopping, and the authors did not observe more data hurting under optimal early stopping. Theory is only established for linear models, with mechanisms in deep networks explained only intuitively.

[Source](https://arxiv.org/pdf/1912.02292)
