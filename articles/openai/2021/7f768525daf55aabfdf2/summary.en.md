---
article_id: 7f768525daf55aabfdf2
source_content_hash: 01a54fdb774a7494ee93db1741ed5270140c36a8f9851dc1ec9c85dd075dfde7
source_summary_hash: 2785d4308d646a181e342e48e5e9ecc862d16a4cb1ab87b76006f58b63e1a01a
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our model works by first summarizing small sections of a book
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: b3564a21e9cf9e8b7769a019cd86afc2252f5f0a00f5e3f1b307453f1d4ee7e1
---

# Summarizing books with human feedback

The research decomposes whole-book summarization recursively into short section summaries and higher-level summaries, fine-tuning GPT-3 with human feedback so evaluators can review long outputs via local summaries. OpenAI reported that the best model received 6/7 scores from evaluators who had read the original book on 5% of cases and 5/7 on 15%, achieved then-best results on BookSum whole-book summarization, and its summaries also supported NarrativeQA question answering.

## Practical use

Offers a method reference for hierarchical long-document summarization and scalable human oversight, especially for tracing summary content and reducing the burden of reading full texts during evaluation.

## Evidence and limitations

Only a minority of summaries reached scores close to human-written summary quality, so it cannot be described as achieving overall human-level performance. Whole-book summarization results do not constitute evidence that the general AI alignment problem is solved.

[Source](https://openai.com/index/summarizing-books)
