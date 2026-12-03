---
article_id: b0b0d8a03e09294cc39e
source_content_hash: 970793517086aaa660ecda5f57a22d200732e7315af11e47e277aa12a02932d1
source_summary_hash: bd2154f96410931d4aad2b049e71d7a4e8017fd5029e446d6bdac45c36f5b6de
generated_at: '2026-12-03T01:54:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Mo ended up finding 4.6x as many labeled bugs as Claude Code’s best
  setup
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:51+00:00'
  input_hash: b9802d4d298bd0267fe798b2faf694b97e3d00399fc79e779d779b30069a5118
---

# Momentic builds software tests that adapt as products change

This post describes how Momentic built an AI testing product using GPT-6.2 Sol and GPT-6 Luna: self-maintaining test suites that automatically update tests after product changes, plus an AI QA engineer named Mo that runs bug bashes and reproduces bugs on web, mobile, and desktop apps. According to the company, from September to November 2026 it tested 1.2 million commits and ran over 3.6 million tests for customers. On its public benchmark QA Bench, Mo reportedly found 4.6 times as many labeled bugs as Claude Code's best configuration.

## Practical use

Useful for understanding intent-based rather than selector-based AI testing architecture (sub-agent division of labor like AI Actions, failure classification, and auto-repair) and the QA Bench evaluation methodology, informing test-automation tool selection and QA process redesign.

## Evidence and limitations

The figures are Momentic self-reported operating metrics for September–November 2026. QA Bench results cover only four open-source apps, withhold source code, and use timed comparisons; the 4.6x figure is company-reported and not independently verified.

[Source](https://openai.com/business/customer-stories/momentic)
