---
article_id: 013fa77665db256fcebb
source_content_hash: eb06c534916b700510448e7a7cfa0d546fe23b567eade23ae5a94c3d4ba10466
source_summary_hash: d260a1f64e7c259f1eea5d56e8f555d384010985c9cfada631457407cd6ea728
generated_at: '2026-12-13T12:42:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an industry-leading 200K token context window, significant reductions
  in rates of model hallucination
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:07+00:00'
  input_hash: 502e99241e8aa955378d0a047521cdc3fc298352b3ec1e9dbadbb2f9cb64e884
---

# Introducing Claude 2.1

Anthropic announced Claude 2.1 with a 200K token context window (about 150,000 words), and reported that hallucination rates dropped 2x versus Claude 2.0, incorrect answers in long-document comprehension fell 30%, and rates of wrongly judging that a document supports a conclusion fell 3-4x. The release also added a beta tool use feature, system prompts, and updated API pricing.

## Practical use

Shows the capability boundaries of Claude 2.1 at the time: tool use enabled connecting to calculators, APIs, and database retrieval; developers could iterate prompts in Workbench; the 200K token context was limited to Claude Pro users.

## Evidence and limitations

Hallucination and accuracy figures come from Anthropic's own evaluation sets, i.e., vendor-reported results; tool use was in early beta, with features as stated at the time of the blog post.

[Source](https://www.anthropic.com/news/claude-2-1)
