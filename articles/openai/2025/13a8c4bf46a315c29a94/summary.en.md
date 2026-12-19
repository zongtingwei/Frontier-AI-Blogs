---
article_id: 13a8c4bf46a315c29a94
source_content_hash: 46a7e6db04e88fa07565be1334092eeea9864fd20e516fa727194a9082fd4e5e
source_summary_hash: 2b4902a9cb71d5f8d3e2f515ead1a257a12dc44c741e941d62193b6792b84653
generated_at: '2026-12-19T06:35:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a new benchmark of 1,266 challenging problems called BrowseComp
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:16+00:00'
  input_hash: 6ae88fbe7372060ac691645d63a35c2f33d701d6ab508eea718d0c0990f674cc
---

# BrowseComp: a benchmark for browsing agents

OpenAI's blog introduces BrowseComp, an open-source benchmark of 1,266 questions with short, unique answers that are hard to find but easy to verify, with topics created by human trainers based on their interests. Questions passed three difficulty checks: they could not be solved by models available at the time (GPT-4o with and without browsing, o1, and an early deep research version), had no answers on the first page of five simple searches, and were hard for others to solve within ten minutes. In validation, human trainers with AI assistants disabled and a two-hour limit solved only 29.2% of questions (with 86.4% matching the reference answers). Model evaluation showed GPT-4o at 0.6% accuracy, 1.9% with browsing, o1 at 9.9%, and Deep Research at 51.5% (that model's training data was specifically targeted at BrowseComp-like tasks); Deep Research with 64 samples per question and best-of-N style aggregation improved accuracy by a further 15%–25%.

## Practical use

Readers can learn the benchmark's question construction method, difficulty criteria, and accuracy figures for various models, and researchers can obtain the benchmark from OpenAI's simple evals GitHub repository to evaluate browsing agents' information-finding ability.

## Evidence and limitations

Questions are limited to short, single-correct answers, and the blog acknowledges the benchmark's relevance to open-ended real user query distributions is unclear. Evaluated models were those available at the time, so results reflect then-current capabilities; Deep Research's training data included BrowseComp-like tasks, possibly inflating its score. The blog also asked that dataset examples not be posted online in text or image form to avoid training-corpus leakage.

[Source](https://openai.com/index/browsecomp)
