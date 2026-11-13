---
article_id: 67b9d6d5f2f5e1969020
source_content_hash: 0070f170f0ccf02a9ca60d6046523aff020ac4112399056f90fd4ba4666dbf6c
source_summary_hash: 472a4bab23aec73e9b12461cc3da1e48457c42b994f2f26bce7164024a57d898
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: His team measures task completion ratio alongside cost per task
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 7da81f8d0503093385828a5036163572eb2c12fe61b55a0b5d1dc4b03a1ddb0f
---

# Working at the frontier: How Rakuten builds agents overnight with Claude Fable 5

Through the testing experience of Rakuten's AI business lead Yusuke Kaji, the article describes Claude Fable 5's self-checking, hypothesis correction, and continuous re-verification against original goals in long-running enterprise tasks. The team says these behaviors reduced overnight manual correction, letting them delegate more complete tasks, and used cross-session memory to avoid repeating mistakes. Rakuten also assigns models by task completion ratio and cost per task, reserving stronger models for work where capability differences genuinely affect outcomes, while human judgment remains the bottleneck for organizational scaling.

## Practical use

Offers observation dimensions for enterprise agent pilots: mid-course error-correction ability, use of cross-session experience, frequency of human intervention, and joint performance on task completion and cost.

## Evidence and limitations

Based mainly on an executive interview and enterprise usage feedback, lacking standardized controlled evaluations; the roughly tenfold issue-resolution speed is a self-reported figure for overall agent use that cannot be attributed to Fable 5 alone, and management agents coordinating people remain exploratory.

[Source](https://claude.com/resources/articles/working-at-the-frontier-rakuten)
