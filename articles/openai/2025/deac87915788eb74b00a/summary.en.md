---
article_id: deac87915788eb74b00a
source_content_hash: d7aa2e18d6f84f22233da1a4a65cc8d78d210f2b8157af6edda10503fb94eac9
source_summary_hash: 519fc0ae910fc716cb12198b92ab0b6112da669e811cd436b1ffc00aa041532a
generated_at: '2026-12-18T02:48:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the team went from reviewing hundreds of contracts each month to more
  than a thousand
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:44+00:00'
  input_hash: dde630c694a639a191eceba8e8ab38f75a8418c69751d61b49691ddf042e5446
---

# Turning contracts into searchable data at OpenAI

OpenAI's internal finance and engineering teams built a contract data agent to handle contracts that grew from hundreds to more than a thousand per month. The workflow has three steps: ingesting files such as PDFs, scans, and phone photos; using retrieval-augmented prompting to extract structured data and flag non-standard clauses; and having finance experts review and confirm ASC 606 classification. The company reports review time was cut in half, results were ready overnight, and headcount did not need to grow with contract volume.

## Practical use

Demonstrates a concrete workflow design for AI document parsing in financial contract management, including structured outputs, citation annotations, and expert review, useful as a reference for similar high-volume document tasks.

## Evidence and limitations

This is an OpenAI internal use case; performance figures such as halved review time and capacity in the thousands are company-reported without independent verification. The post does not specify model versions or technical implementation details.

[Source](https://openai.com/index/openai-contract-data-agent)
