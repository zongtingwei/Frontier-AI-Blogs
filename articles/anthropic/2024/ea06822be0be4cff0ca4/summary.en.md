---
article_id: ea06822be0be4cff0ca4
source_content_hash: 7ce18db3f865ad7c97b24ea33b1cf2fa8917e9ade3787e9ad0ef06998654bbed
source_summary_hash: 286b8766cba0eb291f3a39aedd118669e2ed4e546768ebf15863df0524404e41
generated_at: '2026-11-13T10:52:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve also added the ability to compare the outputs of two or more
  prompts side by side.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 96eacbde140550662f98a72673865d6ce2e971f2d8b3dd66c08f15403b30ce93
---

# Evaluate prompts in the developer console

The article describes the prompt generation, testing, and evaluation workflow then added to the Anthropic Console, where Claude 3.5 Sonnet can draft a prompt from a task description and automatically generate input test cases. Developers can add cases manually or import them from CSV, adjust variable generation requirements and run them in batches, then compare outputs from multiple prompt versions side by side and rate them on a five-point scale with domain experts to judge whether changes improve response quality.

## Practical use

Offers a borrowable prompt-iteration workflow: fix a test set, compare version outputs, and add domain-expert ratings to reduce reliance on judging quality from a few examples.

## Evidence and limitations

It is a feature description without quantified efficiency or quality gains; the representativeness of auto-generated test cases and the consistency of expert ratings still need validation in specific applications.

[Source](https://claude.com/resources/articles/evaluate-prompts)
