---
article_id: 0d77275fad17816f4a4c
source_content_hash: 98df9d396855a97896c909ad7cd7edfc2bc4f314fb90ae39a818a74c55bde9e5
source_summary_hash: adf8f876be743163eafc87ee5a3685b72c5d9655fe27970dbdbbdac925e0ba21
generated_at: '2026-12-04T12:16:48+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Every skill that loads takes up room in the conversation, so this shows
  you which to remove
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:48+00:00'
  input_hash: 4df50407da9bd61e3b94e14ed0484639d9f4021c68fa07bc36244612aac6db13
---

# /skill-doctor Shows the Context Cost of Claude Code Skills

The post announced that `/skill-doctor` in Claude Code listed loaded skills that went unused and showed each skill's context cost. Because every loaded skill occupied room in the conversation, the command showed users which skills to remove instead of leaving them to guess.

## Practical use

It helps identify context consumed by loaded skills and supports informed cleanup of unused skills.

## Evidence and limitations

The post reported only unused status and context cost, with no measured savings; it did not establish that every unused skill should be removed for all future tasks.

[Source](https://claude.com/changelog/claude-code-skill-doctor)
