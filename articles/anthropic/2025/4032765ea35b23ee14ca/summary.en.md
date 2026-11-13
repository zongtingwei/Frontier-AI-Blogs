---
article_id: 4032765ea35b23ee14ca
source_content_hash: 27ac943adf3f1500f3b7de126b4b8a8c6866ba6247a842cda824696f29f83e20
source_summary_hash: 8287bef887d18addb9f6c6e002d8a7add721da5aa29f12cf8a87b17501a6cf8b
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 100 poisoned documents were not enough to robustly backdoor any model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: 23fcacdfbf4fee1405e1d68f43f84fc7e17c7cf90f94592d2678a970131bb1e2
---

# A small number of samples can poison LLMs of any size

Anthropic and collaborators studied pretraining data poisoning on models from 600M to 13B parameters, using fixed trigger words to induce gibberish outputs and varying amounts of clean data and malicious documents. Across 72 trained models, the study reports that 250 malicious documents sufficed to implant a backdoor in this setting, while 100 were not enough to reliably succeed. The findings suggest poisoning effectiveness depends more on the absolute number of malicious samples than their proportion in the training set.

## Practical use

Signals that security research and data governance should attend to small numbers of malicious samples; risk cannot be judged as reduced merely because training corpora grow or contamination ratios fall.

## Evidence and limitations

Evidence is limited to models up to 13B parameters and a simple gibberish backdoor, measured via output perplexity; generalization to larger models, complex harmful behaviors, or post-trained systems remains unclear.

[Source](https://www.anthropic.com/research/small-samples-poison)
