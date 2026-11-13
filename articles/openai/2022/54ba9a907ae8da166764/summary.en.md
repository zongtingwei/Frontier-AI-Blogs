---
article_id: 54ba9a907ae8da166764
source_content_hash: 21d4a904784b3bdd6cdeb96e94202f82f9cac43576386ef1195b34ec38901934
source_summary_hash: 21284b0d834d3d1d4aa395d7fa48f39da96388854f4beef7bb8fcb00a5beaf0c
generated_at: '2026-11-13T10:47:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: which simply moves a span of text from the middle of a document to
  its end.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: c47330e2fce652f492ca03d4b613658fbf3df414eb821d0483d068c36a7d0cfb
---

# Efficient training of language models to fill in the middle

This research abstract describes fill-in-the-middle (FIM) training: a span of text is moved from the middle of a document to its end, teaching an autoregressive language model to complete missing content using surrounding context. The authors report that using a large proportion of such transformations did not harm the original left-to-right generation ability, based on perplexity and sampling evaluations across multiple model sizes, and they examined transformation frequency, structure, and span-selection methods through ablation studies. The model was also offered via API at the time, with a completion benchmark released.

## Practical use

Offers data-construction ideas for training models that support both continuation and middle-span completion, and a research reference for choosing training configurations.

## Evidence and limitations

The page contains only the abstract, without specific model sizes, ablation numbers, or optimal parameters. Defaulting to FIM is the authors' recommendation, with evidence limited to the evaluations described.

[Source](https://openai.com/index/efficient-training-of-language-models-to-fill-in-the-middle)
