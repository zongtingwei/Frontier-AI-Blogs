---
article_id: 320e2d020fad198dfb97
source_content_hash: 255c89ac3b059954e4e5bedadd6fac87765d272f54b9a7591987978cce395125
source_summary_hash: ae65b7db55bbabab12fa12216277c042c05846f244aea21417d3fa1a2c8f7e67
generated_at: '2026-12-16T04:26:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a comprehensive benchmark that evaluates graduate-level knowledge and
  reasoning capabilities across 285 disciplines
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:14+00:00'
  input_hash: 98a35a9e27666fded5e83f4ae6d0935453905982b847c897beeeead2cc15298f
---

# SuperGPQA Technical Report: Scaling LLM Evaluation Across 285 Graduate Disciplines

SuperGPQA is an LLM benchmark spanning 13 discipline categories, 72 fields, and 285 graduate-level disciplines, with 26,529 multiple-choice questions averaging 9.67 options each and at least 50 questions per discipline, emphasizing long-tail areas such as light industry, agriculture, and services. Data construction involved source screening, transcription, and quality checking, using a human-AI collaborative filtering pipeline with over 80 expert annotators and a three-stage quality inspection (rules, model, human) to remove simple or ambiguous questions. It evaluated 6 reasoning models, 28 conversational models, and 17 base models under zero-shot (conversational/reasoning) and five-shot (base) settings at temperature 0; DeepSeek-R1 achieved the highest overall accuracy of 61.82%, with o1-2024-12-17 and DeepSeek-R1-Zero at 60.24%. The report finds instruction tuning substantially improves scores (DeepSeek-V3 at 47.40 vs base 32.14), stronger models perform more evenly across difficulty splits, proprietary model scores rise over time (GPT-4o series 39.76→41.64→44.40), which the report conjectures reflects developers' growing attention to long-tail knowledge; history (CV=0.175) and law (CV=0.126) show the highest discriminative power, while military science, engineering, and management show the lowest; robustness tests with 24 semantically equivalent prompts yielded a maximum standard deviation of 1.37%.

## Practical use

Useful for understanding the design methodology of a benchmark covering long-tail disciplines (human-AI collaborative question construction and three-stage quality control), detailed scores for 50+ models, and the effects of reasoning capability, instruction tuning, and model versioning on graduate-level knowledge reasoning; the annotation pipeline offers methodological reference for building similarly large benchmarks.

## Evidence and limitations

Results are automated accuracy on given multiple-choice questions and depend on question difficulty distribution and quality; the discipline mix skews toward STEM (science, engineering, and medicine together account for 77.2%), with smaller non-STEM samples. The report notes some score differences may suggest data leakage and that Chinese vendors' models may benefit from ties between question sources and Chinese textbooks; all conclusions reflect model versions available at publication and cannot be directly extrapolated to later models.

[Source](https://arxiv.org/pdf/2502.14739)
