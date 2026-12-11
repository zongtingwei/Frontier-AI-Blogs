---
article_id: d9be924d297218fe94bd
source_content_hash: 2bee2aff1674812730d9b1362d9d7bd0b25834e3bb2fb63658fe2576596164f5
source_summary_hash: 0650f604fd4fbcbebe46820ea8c594ace45b5bd44834b6f5c05258ececc4358a
generated_at: '2026-12-11T03:01:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Local code reviews in Claude Code now follow the severity guidance
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:25+00:00'
  input_hash: 48130c53d81259b87e48b9da0927a3ca0b94cedcc06ac314ff8aa8bfe36dc4ee
---

# Local Code Reviews in Claude Code Follow REVIEW.md

The blog announced that local code reviews in Claude Code could follow the severity guidance, skipped paths, and extra checks defined in the root REVIEW.md on the repository's default branch. Teams could run /code-review in Claude Code to check for the issues they cared about.

## Practical use

Teams could apply their existing review conventions directly to local code reviews and keep checks aligned with project requirements.

## Evidence and limitations

At the time, the command worked on any plan that included Claude Code and required Claude Code 2.1.333 or later.

[Source](https://claude.com/changelog/code-review-follows-review-md)
