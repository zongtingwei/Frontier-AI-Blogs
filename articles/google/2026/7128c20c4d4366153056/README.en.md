# Humanity's First Exam: Measuring the Reliability Floor of LLMs

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/85e79e40d23a12f8834e6f3e8608cf698388b4a9aa9570a13ce2548ff0623ba5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-24

Google DeepMind and others introduce the Humanity's First Exam (HFE) benchmark, which measures LLMs' reliability floor on basic tasks rather than capability ceilings. It contains 544 text and multimodal prompts (136 four-prompt task families across 20 foundational subcategories), each family a seed prompt plus three logically equivalent variants, filtered via human scoring (final seed single-attempt accuracy 90.8%) and QA review. Each prompt is sampled 6 times, using pass@4 and family pass@4 (capability ceiling) versus pass4 and family pass4 (reliability floor), graded by a deterministic Gemini 3.1 Pro autorater. Among 18 frontier models, the top five reach 96%–98% pass@1 and 100% family pass@4, but family pass4 averages only 85.8% (80.5%–92.4%), with Family Reliability Gaps of 7.6 to 80.1 percentage points; about 73% of wrong answers involve visual perception (e.g., localization errors 31%, object counting 23%), and higher reasoning effort helps symbolic/text tasks greatly but visual tasks little. Human and model difficulty rankings are negatively correlated (Spearman ρ = −0.64). The report releases a 112-prompt public subset (CC-BY-4.0) with a Kaggle leaderboard; the remaining 432 prompts are a private holdout.

## Practical use

Useful for assessing model consistency under repeated sampling and prompt perturbation and identifying reliability weaknesses such as visual perception; its passk/family passk metrics and public subset can be directly reused for reliability testing and pre-deployment stability checks.

## Evidence and limitations

Seeds and variants were adversarially selected to induce model failures and do not represent a uniform sample of everyday queries; most multimodal images are Gemini-generated and do not cover the full natural photo distribution, grading relies on a single Gemini 3.1 Pro autorater with possible same-vendor bias, the human baseline covers only single attempts on seed prompts, and failure attribution is LLM-judge-approximated and not fully human-verified. Results reflect model behavior at evaluation time and will change with subsequent model versions.

[Source](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf)
