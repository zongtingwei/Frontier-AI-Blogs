---
article_id: bc53ab6b4deee420937b
source_content_hash: c6fad8edd136ddbc864e6a3611f807931aff8d27ed0e653b83cb22fd785a4372
source_summary_hash: 1e518ca96705c485f6e6d61e658ee4bca6b9557b86a56ef00901cb85ce903292
generated_at: '2026-12-23T01:40:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: measures model performance on economically valuable, real-world tasks
  across 44 occupations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:41+00:00'
  input_hash: 84d522025b2b90d7db9210d1230c959f7f611b674ab88f84eeefb4a4a16717a0
---

# OpenAI releases GDPval: measuring model performance on real-world tasks across 44 occupations

OpenAI introduced GDPval, a benchmark covering 44 occupations from the top 9 GDP-contributing US industries, with 1,320 tasks (220 in an open gold set) based on real work products such as legal documents, engineering blueprints, and nursing care plans. Tasks were written by professionals averaging 14 years of experience and went through roughly 5 review rounds. Blind evaluations found Claude Opus 4.1 performed best (rated no worse than humans on nearly half the tasks), GPT-5 stood out on accuracy, and models completed tasks roughly 100x faster and 100x cheaper than human experts — though human oversight and iteration costs were not included.

## Practical use

Readers can learn GDPval's task composition, occupation selection criteria, expert scoring process, and early comparisons of frontier models, useful for assessing models on economically valuable knowledge work or conducting follow-up research via the open gold set and public scoring service.

## Evidence and limitations

The current version is a one-shot benchmark and does not cover real work requiring multi-turn context building, draft iteration, or handling ambiguity; the 100x speed and cost figures reflect only model inference time and API pricing, excluding human steps in actual use. Automated scoring tools are less reliable than human experts, and the scoring service is experimental.

[Source](https://openai.com/index/gdpval)
