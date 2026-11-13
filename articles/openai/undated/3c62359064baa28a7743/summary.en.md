---
article_id: 3c62359064baa28a7743
source_content_hash: e73358ecee6d7883252cdfb1210f09767707692d851bedca1c67ae7fd127600f
source_summary_hash: 4bc7d1354ecd6eed81fc75411ef1b5576c6cacb73fda42a31dbbdb267bbf6e1a
generated_at: '2026-11-13T15:53:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: No training or fine-tuning was performed for any of these results.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 9da0832750022523c4b0ccc1fa38096ac3656699144e02dcb58006483c33a629
---

# The GPT-2 Report: Unsupervised Multitask Learning Through Language Modeling

The report investigates whether language modeling alone can teach multiple tasks, using WebText—slightly more than 8 million documents and 40 GB of text selected through Reddit outbound links, deduplicated and cleaned, with Wikipedia excluded—and comparing four Transformer sizes, the largest being GPT-2 at about 1.5 billion parameters, with byte-level BPE and a 1,024-token context; text prompts or in-context examples elicit tasks without task-specific parameter updates. The authors report state-of-the-art results at the time on seven of eight language-modeling datasets, 55 F1 on the CoQA development set, matching or exceeding three of four supervised baselines, and 63.24% LAMBADA accuracy after stop-word filtering, but aggregate summarization ROUGE was only slightly above randomly selecting three sentences, English-to-French and French-to-English translation scored 5 and 11.5 BLEU, respectively, and Natural Questions exact match was just 4.1%. An 8-gram audit of training–evaluation overlap estimated that document overlap added about 0.5–1.0 F1 on CoQA and identified memorization of repeated text; although larger models supported better task transfer, summaries confused details and performance varied substantially across tasks, leading the authors to state that zero-shot abilities at the time remained far from practical use.

## Practical use

The report helps explain how language modeling transfers to multiple tasks through prompts and naturally occurring examples. Its model-size comparisons, task-specific metrics, and training–evaluation overlap audits provide ways to distinguish fluent language from accurate task performance.

## Evidence and limitations

Here, “zero-shot” means no task-specific training or parameter changes, while translation and factual question answering still receive in-context examples. Some evaluations use detokenization or output filtering, overlap analysis cannot exclude every near-duplicate effect, Winograd contains only 273 questions, and generated examples cannot substitute for reliability evaluation.

[Source](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
