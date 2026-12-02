---
article_id: 9bab7650498e41740749
source_content_hash: 0f87e1239f2814248e14a2f4bbff016e676cf04724e32157f43b71b4431aefb5
source_summary_hash: 37625c973d52ccd0c687f275c8a9f4d3318e4ecf4aac0cf0b4d2367e970700dc
generated_at: '2026-12-02T01:36:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we have direct data on how AI is actually being used
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:36:56+00:00'
  input_hash: e0c8eb58e26d615f06482b93a5e69774ccd7dd8424f755d7b8eb6b6e10379a24
---

# The Anthropic Economic Index: Analyzing AI Labor Market Use from Claude.ai Conversations

Anthropic launched the Anthropic Economic Index, analyzing roughly one million anonymized Claude.ai Free and Pro conversations by matching them to about 20,000 work tasks from the US Department of Labor's O*NET database using the Clio tool. The first report found that Computer and Mathematical occupations account for 37.2% of queries and Arts and Media for 10.3%; about 36% of occupations use AI for at least 25% of their tasks, while only about 4% use it for over 75% of tasks; 57% of task usage reflects augmentation and 43% automation; and usage concentrates in mid-to-high-wage occupations, with both the lowest and highest wage occupations showing low usage. The dataset has been open-sourced on Hugging Face.

## Practical use

It provides real-world usage data plus an open-source dataset and reusable analysis methodology for studying AI's labor market impact, enabling tracking of AI adoption depth by occupational task, automation versus augmentation ratios, wage correlations, and future longitudinal comparisons.

## Evidence and limitations

The data only covers Claude.ai Free and Pro users, so it is not representative of API, Team, or Enterprise users or overall AI usage. It cannot confirm whether conversations were work-related or how replies were used (some apparent automation may actually be augmentation), Clio's classification may err, Claude's inability to generate images means some creative uses are missing, and the report offers no policy recommendations.

[Source](https://www.anthropic.com/research/the-anthropic-economic-index)
