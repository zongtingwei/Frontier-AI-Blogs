---
article_id: bb1464aabad937f897db
source_content_hash: c464243d605411b801995012eb68e4dcc18b2dca49c349829fdcc945735c5d65
source_summary_hash: 2e3a93a81c4977fdfd0497132f6499b303fed5d344b6b957a669fa7dccdc6111
generated_at: '2026-12-19T06:35:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our prototype copies how humans research answers to questions online
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:18+00:00'
  input_hash: 2e00fd0ab77db37ba891cd156d3d79b1f962ae13d13b9dabe93308bafa0d3ec7
---

# WebGPT: Improving the factual accuracy of language models through web browsing

An OpenAI blog post describes fine-tuning GPT-3 to answer open-ended questions using a text-based web browser: the model issues commands such as Search, Find in page, and Quote to collect web snippets, and is required to cite sources for human fact-checking. Training used behavior cloning on human demonstrations, followed by a reward model optimized via reinforcement learning or rejection sampling. On ELI5, the best model's answers were preferred over those written by human demonstrators 56% of the time with comparable factual accuracy; on TruthfulQA it outperformed GPT-3 but still lagged humans.

## Practical use

Useful for understanding an early end-to-end pipeline combining retrieval browsing, source citation, and human feedback to reduce hallucination, plus thinking on deployment and training risks of giving models web access.

## Evidence and limitations

Results are officially self-reported model evaluations, with factual accuracy judged by human assessments of source reliability; on out-of-distribution questions like TruthfulQA the model still cited unreliable sources and made basic errors. It was a prototype of its time, with browsing limited to the Bing search API and existing links, and does not reflect current product capabilities.

[Source](https://openai.com/index/webgpt)
