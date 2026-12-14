---
article_id: ce43ddffc7da364d903a
source_content_hash: b0b186c3c69d9094653321882c89e07011891a77ce92896d94a39b34daa3b57f
source_summary_hash: 5a4cec1a974dd489f0690d7291025a5ee310ca66dd98b84e5d34ac94c96d4c73
generated_at: '2026-12-14T12:41:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: robots can already perform 74% of physical tasks in the US, making
  up 34% of working hours
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:22+00:00'
  input_hash: 327273b1a3ad6b59fe258a44a3156322e506481da1bd5e4c7f7c433647889fed
---

# What Work Can Robots Do? An Exposure Analysis of US Occupations Based on Current Capabilities

Anthropic used Claude to score physical tasks among roughly 19,000 O*NET tasks, building a 0–3 robotic exposure index graded by the level of environmental structure required. Results show current robots could, under some conditions, perform 74% of physical tasks, which account for 34% of total working hours, but are cost-competitive for only 0.3% of tasks; driving and warehouse occupations have the highest exposure, while care and repair occupations have the lowest. If robot prices continue falling about 3% per year, reaching cost competitiveness for 10% of jobs would take around 40 years; a 50-year backtest shows high-exposure occupations subsequently saw clearer wage and employment declines.

## Practical use

Useful for understanding the near-term risk distribution of robotic automation, the cost bottlenecks (manipulation dexterity, price, regulation, and human preferences), and the overlap and differences with LLM-exposed occupations, identifying drivers, packers, and similar jobs as likely affected first.

## Evidence and limitations

Exposure scores rely on Claude ratings and web-searched evidence of current capabilities, making them estimates rather than actual deployment outcomes; cost comparisons are approximations that exclude regulation, preferences, and wage feedback effects. The backtest is historical correlation and does not guarantee future predictions, and findings apply to US data.

[Source](https://www.anthropic.com/research/what-work-can-robots-do)
