---
article_id: 742d30efdc4090c11a97
source_content_hash: 598d1c628945c9f1b62b8702540d3489bbf8635ce6ffe343b098507e57c18cf5
source_summary_hash: f5d7d8618b9c75327a12a31b1593ded51ceaee5b57a385aa446f59f1af352f22
generated_at: '2026-11-13T10:42:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: With Ultrafast, they can investigate multiple potential causes at once
  and get answers without splitting their attention.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: 33396076e05bee1797530bf5c32188a2805068cbb9289026ae15e5f303cfdc9c
---

# How Ultrafast cut incident investigation from hours to minutes at OpenAI

Drawing on interviews with OpenAI engineers, the article describes Codex's Ultrafast high-speed mode, which emphasizes investigating multiple potential causes in parallel, combining logs with Slack context, and reducing attention switching while waiting. One interviewee said that in a security investigation, work to aggregate and normalize data into decision-ready context went from one to two hours to ten to fifteen minutes. Other examples include code refactoring, daily transaction summaries, and browser form operations.

## Practical use

Gives incident response teams a workflow reference for multi-source investigation and rapid follow-up questions, and notes that response latency affects whether engineers are willing to delegate tasks.

## Evidence and limitations

The evidence consists of internal examples and personal accounts, with no consistent measurement methodology, sample size, or controlled experiments disclosed. The investigation times cited do not equal incident recovery time and cannot be generalized to all teams.

[Source](https://openai.com/index/openai-cut-incident-investigation)
