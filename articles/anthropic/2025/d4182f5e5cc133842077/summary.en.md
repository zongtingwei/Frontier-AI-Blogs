---
article_id: d4182f5e5cc133842077
source_content_hash: 7d9cdb5d5c1e7691bd3fc47ff739bf874b96a8483cd6338fca19438b43de905f
source_summary_hash: f58afc24c8cfa8f11f3cd038feafae4f7ecb82e88c359375f3e03d201c81d49f
generated_at: '2026-11-13T15:25:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We conduct the largest pretraining poisoning experiments to date, pretraining
  models from 600M to 13B parameters
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 6e4261b4745b80e77ee303f4736e36a05c1a52086831274880ce38dd8f68da71
---

# Technical Report: LLM Poisoning Attacks Require a Near-Constant Number of Samples

The report investigates whether backdoor data poisoning during LLM pretraining and fine-tuning depends on the poisoned-data fraction, training 72 dense autoregressive Transformers from scratch with 600M–13B parameters and Chinchilla-optimal datasets of 6B–260B tokens; 250 poisoned documents successfully implanted a denial-of-service (DoS) backdoor that produced gibberish after a trigger, exceeding a perplexity-increase threshold of 50 at every scale even though the largest model received 20 times more clean data, whereas 100 poisoned samples failed. Ablations on Pythia-6.9B using an English-to-German language-switching backdoor found that poisoning batch density and frequency had little effect, absolute sample count dominated attack success, and continued clean pretraining slowly reduced success rates. Fine-tuning experiments on Llama-3.1-8B-Instruct and GPT-3.5-turbo found similarly little change in the required poison count when clean data increased by two orders of magnitude, from 1,000 to 100,000 samples, while preserving near-trigger accuracy and baseline capabilities; additional experiments showed that simulated alignment SFT could reduce backdoor success to nearly zero, but did not establish that attacks survive real post-training pipelines.

## Practical use

The findings suggest reassessing poisoning threat models around absolute poisoned-sample counts rather than proportions, while the perplexity threshold, ASR/NTA/CA metrics, and language-switching benchmark provide reproducible evaluation methods for backdoor research. Ablations on data density, ordering, learning rate, and clean training can inform defenses such as data filtering and post-training cleanup.

## Evidence and limitations

Conclusions are limited to DoS and language-switching backdoors with explicit trigger words, excluding more complex behaviors and agentic backdoors; no end-to-end attack through real safety post-training was demonstrated, and persistence under clean training rests on few data points. Scaling trends were fitted with symbolic regression whose functional form depends on search-space constraints, some ablations used small-scale or continued-training approximations, and the language-switching backdoor is an out-of-distribution proxy during pretraining that differs from genuinely harmful backdoors.

[Source](https://arxiv.org/pdf/2510.07192)
