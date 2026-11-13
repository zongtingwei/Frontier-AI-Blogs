---
article_id: 5f87fd9294cc3152f447
source_content_hash: 08976d9846ba42870a392c5e2cefc6d05898f12ca4cb7ebfe9be04b002b1a542
source_summary_hash: d743b3ffce542772bb06781ea176249d2242e18c27aeeab72632b2e68ddce249
generated_at: '2026-11-13T15:31:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT-Rosalind performs best with a problem-weighted normalized score
  of 0.576
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 74e5bbf537cfe0fe704eebd4c553aa4a8cb3ca97db8c5ab02dc01c2f6f905cc3
---

# LifeSciBench: Evaluating Language Models on Realistic, Expert-Level Life Sciences Tasks

LifeSciBench contains 750 tasks spanning seven scientific workflows—evidence handling, analysis, design and optimization, scientific reasoning, validation and operations, translation, and scientific communication—and seven biological domains, authored by 173 PhD scientists with industry experience, reviewed over multiple expert rounds, and validated by 453 independent experts; tasks include prompts, 1,062 supporting items such as images, sequences, tables, and PDFs, and 19,020 expert scoring criteria, averaging 25 per task. Evaluation is single-turn with internet access, uses task-specific rubrics, and reports normalized scores and task pass rates at a 70% threshold: GPT-Rosalind leads with a task-weighted score of 0.576 and a 36.1% pass rate, followed by GPT-5.5 (0.519/25.7%), Gemini 3.1 Pro (0.515/23.6%), GPT-5.4 (0.479/20.7%), and Grok 4.3 (0.399/13.0%). Models perform better on translation and scientific communication but struggle with attached evidence—GPT-Rosalind's pass rate falls from 44.5% on text-only tasks to 28.6%—and exact sequence or structure outputs, where criterion-level success ranges from 18.0% to 46.9%; no model passes 171 tasks (22.8%), and the report cautions that these self-contained tasks do not establish impact in real multi-turn research and that OpenAI both developed the benchmark and supplied evaluated models.

## Practical use

The benchmark helps characterize frontier models' limits in life sciences reasoning, evidence handling, and exact sequence or structure outputs. Its workflow and domain taxonomy, scoring criteria, and analysis of model strengths and weaknesses provide a reference for building or selecting domain benchmarks.

## Evidence and limitations

The single-turn evaluation measures neither multi-turn collaboration nor real research deployment impact, its 750 tasks cannot cover all life sciences problems, and some categories, including scientific communication, have small samples; OpenAI developed it and evaluated its own models, while licensing and biosafety restrictions may limit public release of tasks and materials. Scores reflect task-level capabilities, not evidence of clinical or experimental efficacy.

[Source](https://cdn.openai.com/pdf/b4299379-0a97-4ffa-8b9b-c3fbb299caa9/lifescibench_preprint.pdf)
