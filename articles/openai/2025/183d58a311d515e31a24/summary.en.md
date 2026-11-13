---
article_id: 183d58a311d515e31a24
source_content_hash: 6b213d0063d0bb779f24433daecb3e46c6bc232d4cec27d96e6b8d4d6b6a0b12
source_summary_hash: 5ab27a08bad393e7450abc2b4075fed960ffd781cfbf70c4184409d0c95a76d2
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each agent runs in its own cloud container with no internet access.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: 012cda1ebfede2335be0aa163b43864cb8ebf200921c93113897461b477add8f
---

# Addendum to OpenAI o3 and o4-mini system card: Codex

This short addendum introduces Codex and its software-engineering model codex-1, trained via reinforcement learning on real coding tasks to follow instructions, generate code, and iteratively run tests. Per the configuration described, each agent runs in its own cloud container preloaded with the user's code and dev environment, with network access disabled after setup; users can inspect logs and file references and review, modify, or export code diffs.

## Practical use

Provides a quick way to understand Codex's execution boundaries and result verification methods, clarifying the division between user-configured environments, agent code changes, and human acceptance.

## Evidence and limitations

The text contains no full safety evaluations or result data and cannot substitute for the complete system card; no-internet access was the configuration described at the time, and passing tests does not guarantee code correctness.

[Source](https://openai.com/index/o3-o4-mini-codex-system-card-addendum)
