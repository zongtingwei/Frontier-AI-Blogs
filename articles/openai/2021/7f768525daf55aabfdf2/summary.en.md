---
article_id: 7f768525daf55aabfdf2
source_content_hash: e851e559a45f7149f845cf7f977972f4312792188bb29a62dde01c3b70f09f1a
source_summary_hash: 7ebf14d9ee8c725651c16f0d09ea646296eb0c328fd4917cdccd5d2bf9dbf00d
generated_at: '2026-12-19T06:35:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it achieves a 6/7 rating (similar to the average human-written summary)
  from humans who have read the book
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:18+00:00'
  input_hash: 5f003dbdbe80a1fddcc19648f9ff76c6b252648964839dbe5a33366d9a6684b5
---

# Summarizing Books with Human Feedback: Recursive Task Decomposition and Alignment Research

OpenAI fine-tuned GPT-3 into a book summarization model that summarizes sections first, then recursively aggregates them into higher-level summaries. In human evaluations, readers who had read the book rated the summaries 6/7 (close to average human-written summaries) 5% of the time and 5/7 15% of the time; the model achieved the then-best book summarization results on the BookSum dataset, and its summaries let a zero-shot QA model achieve competitive scores on NarrativeQA. The approach combines RL from human feedback with recursive task decomposition, making evaluation faster and more traceable, and is not limited by the model's context length.

## Practical use

Shows a hierarchical generation and evaluation pipeline for long-text summarization, and how recursive decomposition eases the difficulty of supervising whole-book outputs — useful as a case study in scalable alignment research.

## Evidence and limitations

Results come from OpenAI's blog and paper at the time (arXiv:2109.10862); example books are public-domain and in GPT-3's pretraining data, with separate evaluation only on unseen books. Quality scores come from limited human evaluations (5% and 15%) and do not reflect general performance.

[Source](https://openai.com/index/summarizing-books)
