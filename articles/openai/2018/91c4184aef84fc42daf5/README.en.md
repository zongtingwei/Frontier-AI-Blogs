# Improving Language Understanding with Unsupervised Learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-11

The article describes a two-stage method: pretraining a Transformer with a language modeling objective, then fine-tuning it on smaller supervised datasets, so the same core model handles multiple language tasks with minimal adaptation. Officially reported results reached state-of-the-art at the time on several benchmarks, including commonsense reasoning and reading comprehension, with most experiments using identical hyperparameters and no ensembling. The article also observes that the pretrained model, without task-specific training, shows preliminary zero-shot performance, though its absolute levels are generally still low.

## Practical use

Useful for understanding how generative pretraining supports multi-task transfer, and for the experimental approach of a unified model, reduced task-specific customization, and zero-shot probing.

## Evidence and limitations

Not all datasets exceeded prior results, and pretraining requires substantial compute. Text biases, fragility in out-of-distribution generalization, and the specific mechanisms behind pretraining gains remain unresolved; benchmark scores do not equal comprehensive language understanding.

[Source](https://openai.com/index/language-unsupervised)
