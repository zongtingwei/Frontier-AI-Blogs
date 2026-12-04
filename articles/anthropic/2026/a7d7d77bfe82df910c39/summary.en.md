---
article_id: a7d7d77bfe82df910c39
source_content_hash: 8c3b3f6d96809329175e5d8b95f73546119e87135394402b403fa723b95d2bd0
source_summary_hash: a9d775daadcbaa392ab3452ce7d1c2d86620ca8dcd42bb04995111b6f2ca1e8b
generated_at: '2026-12-04T12:16:47+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Playground doesn't currently save prompt history or evaluate prompts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:47+00:00'
  input_hash: 28dfbbe746c61ca842ebe971e600157dadb6becda1a0dae5532780fd692bbc80
---

# Claude Console Workbench becomes Playground

The changelog renames Workbench in the Claude Console to Playground. It supports every Messages API parameter and provides templates for features such as code execution and web search; users can test models or API features before coding, and each run exposes the full SDK request and API response for direct transfer into code.

## Practical use

It supports interactive validation of API parameters and features, with concrete requests and responses for implementation.

## Evidence and limitations

At the time of the changelog, Playground did not save prompt history or evaluate prompts.

[Source](https://claude.com/changelog/workbench-is-now-playground)
