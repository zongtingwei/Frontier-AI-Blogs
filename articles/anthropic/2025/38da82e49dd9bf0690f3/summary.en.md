---
article_id: 38da82e49dd9bf0690f3
source_content_hash: 1c301e0a6e50b38cee6cb76f02c71ba187b9a5169e1735fbd2c3e843160d046d
source_summary_hash: 727cb42f6110c25e469b810f7d0bd94d99b6f1edd95721f7b09bda7ff60d99d2
generated_at: '2026-11-13T10:49:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'each reference design is graded using a custom testbench: instead
  of absolute assertions'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: 7290bc124e46ddf42396b4b97e1e2be57879559806304d51ae06cd704ebdde9d
---

# Making Claude a better electrical engineer

The article describes Anthropic's collaboration with Diode to improve Claude's ability to generate Zener reference circuit designs from chip documentation, targeting datasheet detail omissions, schematic misreads, and language usage errors. The team used a custom testbench expressing electrical requirements to provide training feedback and folded the improvements into models like Sonnet 4.5; in blind comparisons against Opus 4.1 and Sonnet 4, Diode engineers preferred Sonnet 4.5's designs 80% of the time.

## Practical use

Shows how to convert specialized tasks into evaluable training objectives, particularly the approach of judging designs by electrical constraints rather than fixed component lists.

## Evidence and limitations

Results reflect expert preference on a specific toolchain and reference design task; the article does not state the test set size and reports no fabrication, measured performance, or reliability validation of circuits.

[Source](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)
