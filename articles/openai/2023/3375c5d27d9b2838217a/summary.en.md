---
article_id: 3375c5d27d9b2838217a
source_content_hash: 8f3d3e34022c8ef1166c5c855e5f2e603fdf9e58e6e99bd1acb9f4341980aaa6
source_summary_hash: 901ece3096ae2491bab9284abb3c5824e9cb84fac93c1e94d32608f5ce3cbeeb
generated_at: '2026-12-19T06:35:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it passes a simulated bar exam with a score around the top 10% of test
  takers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:02+00:00'
  input_hash: 8010ecf99f2a5a0920651b466fd72df9d8ec74e0306df531f5755cdf31d223ad
---

# GPT-4: Official Introduction to Multimodal Capabilities, Benchmarks, and Safety Measures

OpenAI introduces GPT-4, a large multimodal model that accepts image and text input and outputs text. It scores around the top 10% of test takers on a simulated bar exam, versus about the bottom 10% for GPT-3.5, and its MMLU performance exceeds GPT-3.5's English score in 24 of 26 languages. After six months of alignment work, it scores 40% higher than the latest GPT-3.5 on internal adversarial factuality evaluations, is 82% less likely to respond to disallowed content requests, and gives compliant responses to sensitive requests 29% more often; text input is available via ChatGPT Plus (with usage caps) and the API, while image input is a research preview initially tested with the single partner Be My Eyes.

## Practical use

Readers can learn GPT-4's capabilities at launch, benchmark scores, API pricing and context lengths (8192/32768 tokens), predictable scaling methods, and the purpose of OpenAI's Evals framework.

## Evidence and limitations

The model still hallucinates facts and makes reasoning errors, has a September 2021 knowledge cutoff, does not learn from experience, and needs human review and other safeguards for high-stakes uses; post-training calibration degrades and jailbreaks remain possible. A few bar exam questions appeared in training data, and while OpenAI says the results are representative, details should be checked against the technical report.

[Source](https://openai.com/index/gpt-4-research)
