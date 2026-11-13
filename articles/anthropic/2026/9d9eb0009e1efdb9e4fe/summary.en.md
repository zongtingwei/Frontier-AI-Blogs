---
article_id: 9d9eb0009e1efdb9e4fe
source_content_hash: 4bbc885e486b43c3a20c1038f912cedb616fda3cf8b4d5fcc8297a6db6963145
source_summary_hash: c4a49e449558cf08f0b9f0324f85cb84d9f5f53104e7f49fb93678e1afdab644
generated_at: '2026-11-13T10:47:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On its hardest subset, the prior Opus model scored around 10%.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 266c3d9ca9efe5293e7491e7617954965cca128816dc10d7fa996e13d849b5a6
---

# Working at the frontier: How Cognition trusts Claude Fable 5 to work through the night

The article describes Cognition's experience testing Claude Fable 5 in Devin: its in-house Frontier Code hardest-subset score rose from about 10% with the prior Opus model to about 30%, with engineers confirming the improvement in hands-on use. Interviewees report the model worked continuously for eight hours with progress, respected explicit constraints during migrations, used internal debugging tools to investigate logs, and acknowledged unknowns in failure analyses. The team is therefore optimistic about long-running cloud agents that proactively surface issues.

## Practical use

Provides a reference for evaluating coding agents by combining real code review, long-task persistence, adherence to migration constraints, and failure diagnosis quality, rather than relying only on benchmark scores.

## Evidence and limitations

Evidence comes from Cognition's in-house benchmarks and interviewee experience, without full sample sizes or independent verification; the eight-hour run is a single case, and the prediction that 90% of future sessions will initiate work proactively is a forecast.

[Source](https://claude.com/resources/articles/working-at-the-frontier-how-cognition-trusts-claude-fable-5-to-work-through-the-night)
