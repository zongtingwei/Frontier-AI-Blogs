---
article_id: 33e5e5bcd68981ac4e0e
source_content_hash: 4220b1dd96e35c784dcdf6ed7be788043e03036d1827ab175793d63fad1ae5e2
source_summary_hash: b1075c6436b98634ac6806228bb0d09769dfee9fe9ae683a0c03c4fb2a7e1bbd
generated_at: '2026-12-23T01:40:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: at least 59.4% of the audited problems have flawed test cases that
  reject functionally correct submissions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:44+00:00'
  input_hash: 59086d39e40c0d3653607db5a8d14a2d06ac2df900ca69f0de4d62333ff3c4f1
---

# Why SWE-bench Verified no longer measures frontier coding capabilities

OpenAI identifies two problems with SWE-bench Verified: flawed tests and training data contamination. Auditing 138 problems the model frequently failed (27.6% of the dataset), it found 59.4% had flawed tests—35.5% overly narrow tests rejecting correct solutions and 18.8% overly broad tests checking unspecified functionality. Automated probing also showed GPT-5.2, Claude Opus 4.5, and Gemini 3 Flash could reproduce gold patches or original problem details, indicating training exposure; benchmark scores rose only from 74.9% to 80.9% over six months.

## Practical use

Explains the specific evidence and audit methodology behind OpenAI's decision to stop reporting SWE-bench Verified, and offers a reference for benchmark design and contamination detection; OpenAI recommends switching to SWE-bench Pro and privately held evaluations such as GDPVal.

## Evidence and limitations

The audit covered only 138 problems o3 did not stably solve, judged by human annotation, so conclusions apply to that subset; contamination probing used non-reasoning models with capability gaps. The analysis is OpenAI's self-reported work, and even SWE-bench Pro is acknowledged to be imperfect with a few contamination cases.

[Source](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)
