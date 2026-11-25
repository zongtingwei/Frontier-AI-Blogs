---
article_id: 7128c20c4d4366153056
source_content_hash: c2151962f92c1604460e37c3f8ea3af31718e5d82f871a5873600f792efe8da0
source_summary_hash: ecefc36d8601851ae4ad51803d398ee0f33533a668e113ddf33470f7bd4d2a24
generated_at: '2026-11-25T01:23:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a benchmark consisting of 544 text and multimodal prompts across 20
  foundational subcategories
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T01:24:38+00:00'
  input_hash: 290b1939edac6f295e229e403e3a37b74a4943d8f2341b958b8bf53a89d8b048
---

# Humanity's First Exam: Measuring the Reliability Floor of LLMs

Google DeepMind and others introduce the Humanity's First Exam (HFE) benchmark, which measures LLMs' reliability floor on basic tasks rather than capability ceilings. It contains 544 text and multimodal prompts (136 four-prompt task families across 20 foundational subcategories), each family a seed prompt plus three logically equivalent variants, filtered via human scoring (final seed single-attempt accuracy 90.8%) and QA review. Each prompt is sampled 6 times, using pass@4 and family pass@4 (capability ceiling) versus pass4 and family pass4 (reliability floor), graded by a deterministic Gemini 3.1 Pro autorater. Among 18 frontier models, the top five reach 96%–98% pass@1 and 100% family pass@4, but family pass4 averages only 85.8% (80.5%–92.4%), with Family Reliability Gaps of 7.6 to 80.1 percentage points; about 73% of wrong answers involve visual perception (e.g., localization errors 31%, object counting 23%), and higher reasoning effort helps symbolic/text tasks greatly but visual tasks little. Human and model difficulty rankings are negatively correlated (Spearman ρ = −0.64). The report releases a 112-prompt public subset (CC-BY-4.0) with a Kaggle leaderboard; the remaining 432 prompts are a private holdout.

## Practical use

Useful for assessing model consistency under repeated sampling and prompt perturbation and identifying reliability weaknesses such as visual perception; its passk/family passk metrics and public subset can be directly reused for reliability testing and pre-deployment stability checks.

## Evidence and limitations

Seeds and variants were adversarially selected to induce model failures and do not represent a uniform sample of everyday queries; most multimodal images are Gemini-generated and do not cover the full natural photo distribution, grading relies on a single Gemini 3.1 Pro autorater with possible same-vendor bias, the human baseline covers only single attempts on seed prompts, and failure attribution is LLM-judge-approximated and not fully human-verified. Results reflect model behavior at evaluation time and will change with subsequent model versions.

[Source](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf)
