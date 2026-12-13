# SimpleQA: OpenAI's benchmark for measuring short-form factuality in large language models

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/cca3809270242e8f280a4edf2141800d2580c95a0772b654b805a7152f7227ff.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-11-07

This technical report introduces SimpleQA, a benchmark of 4,326 short fact-seeking questions for evaluating whether models answer brief factual questions correctly and whether they 'know what they know.' Questions were adversarially collected by AI trainers against GPT-4 responses, requiring a single, uncontested, time-invariant answer, retained only when two trainers independently agreed; a prompted ChatGPT classifier grades answers as correct, incorrect, or not attempted, and spot-checking on 1,000 questions estimated a benchmark error rate of about 3%. Results show larger models are more accurate: OpenAI o1-preview scored highest with 42.7% correct (F-score 44.8), GPT-4o 38.2%, with both GPT-4o and Claude below 50%; Claude models abstain more, e.g., Claude-3.5-Sonnet scored 28.9% correct with a 35.0% abstention rate. Calibration was measured two ways—self-reported confidence and answer frequency over 100 repetitions of the same question—finding larger models (like o1-preview) better calibrated, though self-reported confidence generally exceeds actual accuracy.

## Practical use

Useful for evaluating model accuracy and abstention behavior on short factual questions and measuring confidence calibration. The report provides question design criteria, grading prompt templates, and formulas for F-score and penalized metrics, enabling researchers to reproduce the evaluation or build similar benchmarks.

## Evidence and limitations

It covers only short factual questions with single verifiable answers, so generalization to factuality in long-form responses remains an open question; questions must be answerable as of December 31, 2023, so new knowledge is excluded. Grading relies on a ChatGPT classifier without formal study (a 300-sample manual check found only 2 discrepancies), reference answers have an estimated ~3% error rate, and grading prompts include specific leniency rules for numbers and name spellings, making results sensitive to those settings.

[Source](https://arxiv.org/pdf/2411.04368)
