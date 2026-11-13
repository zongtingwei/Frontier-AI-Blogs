# Technical Report: LLM Poisoning Attacks Require a Near-Constant Number of Samples

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/8b8c5e05deedff10c93be7d49555d9c41028e18bc902dad428da759ad3358f5a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-08

The report investigates whether backdoor data poisoning during LLM pretraining and fine-tuning depends on the poisoned-data fraction, training 72 dense autoregressive Transformers from scratch with 600M–13B parameters and Chinchilla-optimal datasets of 6B–260B tokens; 250 poisoned documents successfully implanted a denial-of-service (DoS) backdoor that produced gibberish after a trigger, exceeding a perplexity-increase threshold of 50 at every scale even though the largest model received 20 times more clean data, whereas 100 poisoned samples failed. Ablations on Pythia-6.9B using an English-to-German language-switching backdoor found that poisoning batch density and frequency had little effect, absolute sample count dominated attack success, and continued clean pretraining slowly reduced success rates. Fine-tuning experiments on Llama-3.1-8B-Instruct and GPT-3.5-turbo found similarly little change in the required poison count when clean data increased by two orders of magnitude, from 1,000 to 100,000 samples, while preserving near-trigger accuracy and baseline capabilities; additional experiments showed that simulated alignment SFT could reduce backdoor success to nearly zero, but did not establish that attacks survive real post-training pipelines.

## Practical use

The findings suggest reassessing poisoning threat models around absolute poisoned-sample counts rather than proportions, while the perplexity threshold, ASR/NTA/CA metrics, and language-switching benchmark provide reproducible evaluation methods for backdoor research. Ablations on data density, ordering, learning rate, and clean training can inform defenses such as data filtering and post-training cleanup.

## Evidence and limitations

Conclusions are limited to DoS and language-switching backdoors with explicit trigger words, excluding more complex behaviors and agentic backdoors; no end-to-end attack through real safety post-training was demonstrated, and persistence under clean training rests on few data points. Scaling trends were fitted with symbolic regression whose functional form depends on search-space constraints, some ablations used small-scale or continued-training approximations, and the language-switching backdoor is an out-of-distribution proxy during pretraining that differs from genuinely harmful backdoors.

[Source](https://arxiv.org/pdf/2510.07192)
