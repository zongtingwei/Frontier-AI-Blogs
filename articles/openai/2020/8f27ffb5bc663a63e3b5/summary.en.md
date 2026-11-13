---
article_id: 8f27ffb5bc663a63e3b5
source_content_hash: f1ffc1dcee6006d667e9ab8c3898f3ee5742ac644b08be7314c2b131b0225f55
source_summary_hash: 492b6d46f3f3f91a38627eb6619f037c1268f83108f9f6aedea4b915aa9745d3
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: For all tasks, GPT‑3 is applied without any gradient updates or fine-tuning
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: 510a5fffd4da60db37eb8b75177cd874bc3b1b98c249e7acb87565300c543ef8
---

# Language Models are Few-Shot Learners

The study introduces GPT-3, a 175-billion-parameter autoregressive language model that completes tasks via text instructions and a few examples, with no gradient updates or task-specific fine-tuning during evaluation. According to the official report, scaling up the model improved few-shot performance, yielding strong results in translation, question answering, cloze completion, and some on-the-fly reasoning tasks, sometimes competing with prior fine-tuned methods. The abstract also notes difficulties on some datasets and the societal impacts of generated news.

## Practical use

Helps clarify the distinction between in-context few-shot learning and parameter fine-tuning, and shows the range of tasks covered by GPT-3 research.

## Evidence and limitations

Only an abstract is provided, with no per-task scores or full experimental design; some datasets carry methodological issues from large-scale web training, and news indistinguishable from real does not mean content is reliable.

[Source](https://openai.com/index/language-models-are-few-shot-learners)
