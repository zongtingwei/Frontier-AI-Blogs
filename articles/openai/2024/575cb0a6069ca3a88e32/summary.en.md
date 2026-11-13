---
article_id: 575cb0a6069ca3a88e32
source_content_hash: ac291345f6d448ca374d881f9012b8fc3a6af18857f1be319573235d300d2b72
source_summary_hash: fcc9156e51540e829601a5473699e72aa9143588cde191fd23264601940d1cc4
generated_at: '2026-11-13T10:56:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We asked AI trainers to manually insert these mistakes into code written
  by ChatGPT
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: 4815aad73fefb31d357de2b03fd1785c8b025e9abca6168deb62c4103c24da7f
---

# Finding GPT-4's Mistakes with GPT-4

The article describes CriticGPT, a GPT-4-based model trained to critique code answers and help humans find errors, trained on data with human-inserted defects and corresponding feedback. In OpenAI's experiments, critiques from human-model collaboration were preferred over purely human critiques in over 60% of comparisons, and for naturally occurring defects, CriticGPT's critiques were preferred over ChatGPT's 63% of the time. The work also uses inference-time search to tune the trade-off between catching problems and producing hallucinations.

## Practical use

It offers a reference for designing assistive critique tools for RLHF annotation and code review, especially for comparing the quality of purely human, purely model, and human-model collaborative critiques.

## Evidence and limitations

Preference ratios are not defect-detection accuracy; experiments mainly covered short answers and locally identifiable errors, the model still hallucinates and can mislead annotators, and reliable oversight of complex tasks remains unsolved.

[Source](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)
