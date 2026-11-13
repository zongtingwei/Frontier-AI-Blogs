# LifeSciBench: Evaluating Language Models on Realistic, Expert-Level Life Sciences Tasks

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/830d366ed65061a7c2b404e7f93231cf96f44ff5fef702c268d7296ed8edfb9b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

LifeSciBench contains 750 tasks spanning seven scientific workflows—evidence handling, analysis, design and optimization, scientific reasoning, validation and operations, translation, and scientific communication—and seven biological domains, authored by 173 PhD scientists with industry experience, reviewed over multiple expert rounds, and validated by 453 independent experts; tasks include prompts, 1,062 supporting items such as images, sequences, tables, and PDFs, and 19,020 expert scoring criteria, averaging 25 per task. Evaluation is single-turn with internet access, uses task-specific rubrics, and reports normalized scores and task pass rates at a 70% threshold: GPT-Rosalind leads with a task-weighted score of 0.576 and a 36.1% pass rate, followed by GPT-5.5 (0.519/25.7%), Gemini 3.1 Pro (0.515/23.6%), GPT-5.4 (0.479/20.7%), and Grok 4.3 (0.399/13.0%). Models perform better on translation and scientific communication but struggle with attached evidence—GPT-Rosalind's pass rate falls from 44.5% on text-only tasks to 28.6%—and exact sequence or structure outputs, where criterion-level success ranges from 18.0% to 46.9%; no model passes 171 tasks (22.8%), and the report cautions that these self-contained tasks do not establish impact in real multi-turn research and that OpenAI both developed the benchmark and supplied evaluated models.

## Practical use

The benchmark helps characterize frontier models' limits in life sciences reasoning, evidence handling, and exact sequence or structure outputs. Its workflow and domain taxonomy, scoring criteria, and analysis of model strengths and weaknesses provide a reference for building or selecting domain benchmarks.

## Evidence and limitations

The single-turn evaluation measures neither multi-turn collaboration nor real research deployment impact, its 750 tasks cannot cover all life sciences problems, and some categories, including scientific communication, have small samples; OpenAI developed it and evaluated its own models, while licensing and biosafety restrictions may limit public release of tasks and materials. Scores reflect task-level capabilities, not evidence of clinical or experimental efficacy.

[Source](https://cdn.openai.com/pdf/b4299379-0a97-4ffa-8b9b-c3fbb299caa9/lifescibench_preprint.pdf)
