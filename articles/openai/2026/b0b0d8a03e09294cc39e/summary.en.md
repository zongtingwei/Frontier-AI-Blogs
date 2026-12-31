---
article_id: b0b0d8a03e09294cc39e
source_content_hash: b51623ccd790f9ee51a192d6708ea0940eaccbefc7672dfed3f069f36d939df8
source_summary_hash: 7d9560df8420c86fb410519a52109be07a9d3832d5a3055915653a19037ef443
generated_at: '2026-12-31T05:26:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Mo ended up finding 4.6x as many labeled bugs as Claude Code’s best
  setup
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:56+00:00'
  input_hash: 71b998bdf54d7003729368a7374ae76a12f74875d0a8fb503a399ff4162fd9e6
---

# Momentic builds self-adapting software tests with GPT-6.2 Sol and GPT-6 Luna

Momentic builds self-maintaining test suites on GPT-6.2 Sol and GPT-6 Luna: engineers describe goals in natural language, and three agent types—AI Actions, failure classification, and auto-repair—run tests, diagnose failures, and update tests as product UIs change. Its AI QA engineer Mo can run bug bashes on web, mobile, and desktop apps, filing bugs with reproduction steps, logs, and screen recordings, and convert bugs into regression tests. The company reports testing 1.2 million commits and running over 3.6 million tests from September to November 2026, and on its own QA Bench Mo found 4.6x as many labeled bugs as Claude Code's best setup.

## Practical use

Shows a concrete approach to intent-driven testing replacing selector-based scripts, the multi-sub-agent architecture, and the benchmark design of QA Bench (four open-source apps, equal time limits, no source-code access, human-labeled scoring), useful for evaluating and comparing AI testing tools.

## Evidence and limitations

The usage figures and 4.6x comparison are Momentic's own self-reported results from a self-built benchmark, covering only four open-source apps and a specific time window, with no third-party audit. Product capabilities reflect the blog at time of writing and may not match current availability.

[Source](https://openai.com/business/customer-stories/momentic)
