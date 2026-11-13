---
article_id: 2b654ab1722c364faca8
source_content_hash: b16430830e15f1f93ca7791fcc1663bc8e62e76c020f103d9c5474a82a552817
source_summary_hash: 52c4bb0e3e8e23c8e4015ab0cd3ee2964341df73a3e7827054eff282122335a1
generated_at: '2026-11-13T10:48:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: You want to give it tools that are shaped to its own abilities.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 7e49e3709c64bd6ea069b7e824df147f9c213a66eb6cf42f895cca07a7f36272
---

# Seeing like an agent: how we design tools in Claude Code

The article recounts how the Claude Code team adjusted tools to model capabilities: the questioning feature went through attempts with plan parameters and Markdown formatting before becoming a standalone AskUserQuestion, and the to-do list was progressively replaced by a Task tool supporting dependencies and cross-agent updates. The team also moved from pre-retrieving code snippets to letting the model search actively, and controlled context load via Skills' progressive disclosure and a dedicated documentation-lookup subagent, emphasizing continuous observation of outputs and re-validation of old assumptions.

## Practical use

Offers concrete design cases for agent developers deciding when to add tools, adjust interfaces, or isolate retrieval context.

## Evidence and limitations

Conclusions come from the Claude Code team's iterative experience without unified quantitative comparisons; whether a tool works depends on model capability, task goals, and runtime environment.

[Source](https://claude.dev/blog/seeing-like-an-agent)
