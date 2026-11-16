---
article_id: 4cf8451d87a39eda1c1d
source_content_hash: 9b6627712749cbc217510acea677ac8a6c55f8b0f8dc7484966cf34779cdc0c7
source_summary_hash: eaeec54d9d4c631be8e2562c475fdeaf92115f712169c4c7cf074b31363053e9
generated_at: '2026-11-16T15:50:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: AlphaCode 2 solves 43% of problems within 10 attempts, close to twice
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: 9f7119444c20b5f2cf44c10891429f3a9d2235466dc3b018c77a2f9d7357423a
---

# AlphaCode 2 Technical Report

AlphaCode 2 is a competitive programming system powered by Gemini Pro, comprising five components: a policy model, massive sampling, filtering, clustering, and a scoring model. It samples up to one million C++ programs per problem, filters out roughly 95% via public tests, generates new test inputs with a dedicated model and clusters by runtime behavior, then a second fine-tuned Gemini Pro scoring model picks one candidate from each of the 10 largest clusters, submitting at most 10 solutions. The policy model, trained toward GOLD, is first fine-tuned on an updated CodeContests dataset (~15,000 problems, 30 million human code samples) and then on higher-quality data. Across 12 Codeforces contests with 8,000+ participants (77 problems), AlphaCode 2 solved 43% of problems—about 1.7x the original AlphaCode's 25%—estimated at the 85th percentile, exceeding 99.5% of competitors in its best two contests; it matches the original's million-sample performance with only ~100 samples, a ~10,000x sample-efficiency gain. The report notes the system relies on heavy trial-and-error and filtering, making it costly and hard to scale; with human-specified additional filters it would exceed the 90th percentile.

## Practical use

Shows the full pipeline design of a competition-level code generation system: fine-tuning strategy, allocation of a million-sample budget, execution-behavior-based clustering and scoring reranking, and a log-linear relation between sample count and solve rate—useful for code generation, sampling-based search, and candidate reranking engineering.

## Evidence and limitations

Evaluation covers only 77 problems from 12 Codeforces contests, and rankings are author estimates based on normalized scores and simulated time penalties rather than official standings. The system was not validated on general instruction-following programming tasks, the report itself flags high cost and dependence on filtering, and the speculation that Gemini Ultra would improve results is untested.

[Source](https://storage.googleapis.com/deepmind-media/AlphaCode2/AlphaCode2_Tech_Report.pdf)
