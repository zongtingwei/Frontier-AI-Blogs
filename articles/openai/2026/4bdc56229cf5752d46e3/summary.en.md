---
article_id: 4bdc56229cf5752d46e3
source_content_hash: 2a8b14860ab055708a35effe4d0a6e2ef8b015b04b11954a3882577276ba3d07
source_summary_hash: bacf11b41469ce54b877bfd93e6d6823d4f3bd2e7cb59eefbd94d694cd0082e2
generated_at: '2026-11-21T03:17:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: uses GPT to turn unstructured text and images into quantitative measurements
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:07+00:00'
  input_hash: f1b86ef9928ef57dac7ba2c57c5144fde5e09bc6f232732eeeb4e8c08f3fe6be
---

# Scaling social science research

OpenAI's economic research team released GABRIEL, an open-source Python toolkit that uses GPT to turn unstructured text and images into quantitative measurements. Researchers describe in plain language what they want to measure, and the tool applies that question uniformly across thousands to millions of documents and returns scores. It also provides helper features including dataset merging, deduplication, passage encoding, theoretical construct guidance, and text de-identification.

## Practical use

Economists, social scientists, and data scientists can use it to consistently annotate qualitative data such as syllabi, interviews, and reviews at scale, reducing repeated manual coding; tutorial notebooks are included, keeping the technical barrier low.

## Evidence and limitations

Accuracy is based on self-reported benchmarks from the official paper across multiple scenarios, and performance varies by measurement task and data type; researchers should still validate results themselves before drawing conclusions.

[Source](https://openai.com/index/scaling-social-science-research)
