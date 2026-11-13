# On the quantitative analysis of decoder-based generative models

Source: https://openai.com/index/on-the-quantitative-analysis-of-decoder-based-generative-models

# On the quantitative analysis of decoder-based generative models

![On The Quantitative Analysis Of Decoder Based Generative Models](https://images.ctfassets.net/kftzwdyauwt9/dc69b05f-82e6-46cc-4ba3583e9ce5/22f6616def67d45acc87ca56764356c8/image-9.webp?w=3840&q=90&fm=webp)

## Abstract

The past several years have seen remarkable progress in generative models which produce convincing samples of images and other modalities. A shared component of many powerful generative models is a decoder network, a parametric deep neural net that defines a generative distribution. Examples include variational autoencoders, generative adversarial networks, and generative moment matching networks. Unfortunately, it can be difficult to quantify the performance of these models because of the intractability of log-likelihood estimation, and inspecting samples can be misleading. We propose to use Annealed Importance Sampling for evaluating log-likelihoods for decoder-based models and validate its accuracy using bidirectional Monte Carlo. The evaluation code is provided at [this https URL(opens in a new window)](https://github.com/tonywu95/eval_gen). Using this technique, we analyze the performance of decoder-based models, the effectiveness of existing log-likelihood estimators, the degree of overfitting, and the degree to which these models miss important modes of the data distribution.

## Authors

## Related articles

[View all](https://openai.com/news/)
