---
article_id: bb1464aabad937f897db
source_content_hash: 1881ca20526e3d8cf124b66c30f7c2187b6b32ec3fdd9180acb58efc252cfb2e
source_summary_hash: dc0b13a41e6266e2d31be5d449e81f360e6de95627c1c5cc26b46b070028ce53
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our prototype copies how humans research answers to questions online
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 0898dcd8b3a993c85fd7127027ff928d30e80869ed19d0615fcc5a1641686bd9
---

# WebGPT: Improving the factual accuracy of language models through web browsing

WebGPT is a prototype that fine-tunes GPT-3 to use a text-based browser to search, visit web pages, and collect citations, combining human demonstrations with preference-based reward optimization for answers. OpenAI reported that in ELI5 question evaluations the best model was preferred over human demonstration answers 56% of the time, with similar factual accuracy; the model outperformed GPT-3 on TruthfulQA but still trailed humans, and unfamiliar questions and unreliable sources remained challenges.

## Practical use

Provides a research reference for building retrieval- and citation-based QA systems and designing verifiable human feedback pipelines.

## Evidence and limitations

Preference rates do not equal factual correctness, and in-distribution performance may not transfer to unfamiliar scenarios. Citations may come from unreliable or selectively chosen sources and can make wrong answers seem more authoritative.

[Source](https://openai.com/index/webgpt)
