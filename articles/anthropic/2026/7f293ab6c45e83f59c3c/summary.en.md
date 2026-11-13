---
article_id: 7f293ab6c45e83f59c3c
source_content_hash: d747eca07ad275ffec9447a316b4ff512e33a7efbd87b788c644735bf250d9e5
source_summary_hash: 8c2b3a9ec095b35a69d8ff3562be75e5f684355864b80fc3dc23d5a177628072
generated_at: '2026-11-13T10:47:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Skills are folders of instructions, scripts, and resources that agents
  can discover and use
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 213c30801fd4001fafaa37c42d3c0ca4aa7d7f024dcdde6d3f49b2986ed87f0b
---

# Lessons from building Claude Code: How we use skills

The article summarizes Anthropic's internal experience with hundreds of Claude Code skills, grouped into nine categories: tool use, verification, data analysis, workflows, scaffolding, code review, deployment, debugging, and operations. It stresses that skills are folders of instructions, scripts, and resources, and recommends documenting real failure points, using progressive loading, clear trigger descriptions, reusable code, and on-demand hooks, plus distribution via repositories or plugin marketplaces and improvement through usage logs and ongoing maintenance.

## Practical use

A useful reference for teams designing skill libraries, especially for clarifying a single skill's scope, organizing reference material, capturing common failure points, and choosing distribution methods.

## Evidence and limitations

The practices come from internal engineering experience with no quantitative data or controlled experiments showing skills improve quality; the taxonomy is not a complete standard, and feature descriptions reflect the article's publication time.

[Source](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills)
