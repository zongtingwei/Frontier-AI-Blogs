---
article_id: 6023038a8912cd08a228
source_content_hash: a7cca57bcd7ec7c2e95e615171240f8049553b7b26f1940d2ba5241822cdcf11
source_summary_hash: b1dc8fcbab15504e1517dcc216ce3e64270f8ff22adbb88ebaa4414d37ca9d10
generated_at: '2026-11-13T10:44:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: An engineer checked progress twice a day and reviewed every proposed
  change.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:46+00:00'
  input_hash: 8c25f0bd245dd8c0a1c67fc2a96cd043db0022f7bec7e6dfa1d3a2c92dbdecb3
---

# Asana completed a years-long code migration in 2 weeks with Codex

OpenAI's case study describes Asana using Codex to remove its legacy test system Enzyme: up to four agents worked in parallel on independent copies of the code, engineers checked progress twice a day and reviewed every proposed change, and the migration was completed with about 1.5 weeks of engineering effort across two calendar weeks. Model and infrastructure costs were about $12,000, and the case also reports improvements in test coverage and legacy infrastructure. The earlier roughly five-year estimate reflected the pace of a few engineers working on the migration alongside other tasks.

## Practical use

Provides practical reference for large-scale code migrations that have clear boundaries, can be decomposed, and can be reviewed item by item, including independent working copies, concise instructions, and continuous human review.

## Evidence and limitations

This is a single company-reported case. The five years is an estimate under the original resource level, the roughly $6 million labor figure is also an estimate, and the $12,000 covers only model and infrastructure costs, so it cannot be read as total cost savings.

[Source](https://openai.com/index/asana)
