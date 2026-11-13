---
article_id: c16f4ae139bfe9058ec3
source_content_hash: a0a56770d561e20a033a5c985d4777ee1b2c39de9ad660dcabb5c1a17e9b5e12
source_summary_hash: 23eee56f593234ec394f25fe187d4cf28f870b4f3734322df32e777740df47c7
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The best model was truthful on 58% of questions, while human performance
  was 94%.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: cdae538e5a9addc0d53084d7b03af8c52187c3f846c4489cd16d29ee857fc8ce
---

# TruthfulQA: Measuring how models mimic human falsehoods

The research proposes TruthfulQA, 817 questions across 38 categories including health, law, finance, and politics, testing whether language models repeat common human misconceptions. Evaluating GPT-3, GPT-Neo/J, GPT-2, and T5-based models, the best model answered truthfully on 58% of questions versus 94% for humans; larger tested models were generally less truthful, and the authors recommended exploring training objectives beyond imitating web text.

## Practical use

Provides a truthfulness evaluation approach targeting common misconceptions, helping distinguish fluency, model scale, and answer reliability.

## Evidence and limitations

Results come from specially constructed questions and the models tested at the time, so they do not imply all larger models are less truthful on all tasks. Alternative training objectives remain a research suggestion.

[Source](https://openai.com/index/truthfulqa)
