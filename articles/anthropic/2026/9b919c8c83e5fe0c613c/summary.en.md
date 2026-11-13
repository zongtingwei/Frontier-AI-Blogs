---
article_id: 9b919c8c83e5fe0c613c
source_content_hash: 840511037c3d9c0bb758f0dbbce63102ba713f38916ba8b25936b6b276d109b6
source_summary_hash: 0c5079c30cdfc10f5bccfce434edb072936cd6da44fe461ef43db706be03fb8d
generated_at: '2026-11-13T10:45:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Contribution data is calculated by matching Claude Code session activity
  with GitHub commits and PRs.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 344eff8857d45575d8c1b450ba233664e5b675ec0f3cf388cafe39cea73220c0
---

# Understand Claude Code's impact with contribution metrics

The article describes Claude Code contribution metrics, then in beta for Team and Enterprise customers, which link Claude Code session activity to GitHub commits and PRs to show AI-assisted merged PRs, lines of committed code, and individual adoption. The system counts only high-confidence matches as assisted contributions, and admins can view the data in existing analytics panels. Anthropic also self-reported a 67% increase in merged PRs per engineer per day internally and recommends interpreting changes alongside existing metrics like DORA.

## Practical use

Provides a reference for engineering teams building a linked view of AI usage and delivery activity, useful for observing adoption distribution and analyzing jointly with quality, stability, and cycle-time metrics.

## Evidence and limitations

The internal growth figure is observational self-reporting and cannot prove causation by Claude Code alone. PR counts and lines of code incompletely measure productivity or quality, and conservative matching may undercount assisted contributions.

[Source](https://claude.com/resources/articles/contribution-metrics)
