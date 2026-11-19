---
article_id: 26707458be0a4e394642
source_content_hash: d811930c069f6b688df855a07745a05b1cb0aced5c2670fa9131b81f2447522d
source_summary_hash: 092cdf2bf3b2a3e3d3b982dbe0d9410040779aebb0ebd9bfba89381760a75402
generated_at: '2026-11-19T05:33:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "standard LSTM architectures, when properly\n                     \
  \                             regularised, outperform more recent models"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:17+00:00'
  input_hash: 22e4c377b9f1ebf7bac15a66ae3912c1bb7b850302cc0fc8d521d8d83ef2ae8b
---

# On the State of the Art of Evaluation in Neural Language Models

This DeepMind report (arXiv:1707.05589, ICLR 2018 submission) uses the Google Vizier black-box hyperparameter tuner to re-compare LSTM, Recurrent Highway Network (RHN), and NAS architectures under equal regularization and parameter budgets (10M/24M/27M/46M) on Penn Treebank and Wikitext-2 word-level language modeling and Enwik8 character-level modeling. A properly regularized and tuned shallow LSTM achieves 59.6 test perplexity on Penn Treebank with 10M parameters and 58.3 with 24M and 4 layers, beating the RHN (65.4) and NAS (62.4-64.0) results reported in their original papers; on Wikitext-2 a 24M LSTM reaches 65.9, a new best, while on Enwik8 the three are roughly tied (LSTM/RHN 1.30-1.31 BPC, NAS 1.33-1.40), slightly below the then-best, attributed to training only 14 epochs. The analysis finds the three recurrent cells have similar capacity, with apparent differences mainly from trainability and regularization; embedding sharing, variational dropout, and reduced projections contribute significantly, and seed-based noise estimates suggest perplexity gaps of about 1.0 are needed for statistically robust differences. The report concludes that prior claims of new architectures beating LSTM stemmed from failed replications due to insufficient hyperparameter control.

## Practical use

Shows that apparent architectural advances on language modeling benchmarks may just reflect hyperparameter tuning differences, and provides reliable baseline numbers (Penn Treebank 58.3, Wikitext-2 65.9, Enwik8 1.30 BPC) plus ablations of individual features like dropout variants, embedding sharing, and hyperparameter sensitivity. Its controlled-comparison methodology and noise estimation approach can be applied to other deep learning experiment designs.

## Evidence and limitations

Conclusions are limited to the three recurrent architectures and three language modeling datasets tested; the comparison relied on large compute (~1500 tuning trials) and the authors admit no cheap practical methodology is provided, while controlling hyperparameters on larger tasks like machine translation remains unverified and more costly. The authors acknowledge they cannot fully rule out their setup favoring LSTM, and there is insufficient data on deeper NAS variants to judge whether they overfit Penn Treebank; this is an ICLR 2018 review version, with results as reported at that time.

[Source](https://arxiv.org/pdf/1707.05589)
