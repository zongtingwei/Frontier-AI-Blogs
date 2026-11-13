---
article_id: d7d85a7e9e59476d9d9d
source_content_hash: db4e3d5ae2eca86f99a069a988166b90c0c3e5f5969f4e9b01b11e01878f6a1f
source_summary_hash: ca7c222f94256160ef298d4ba960770cb915ae4ad6ba903ef1028e25e0ec328d
generated_at: '2026-11-13T10:56:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Approximately two-thirds of election-related conversations asked Claude
  to analyze and explain political systems,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:24+00:00'
  input_hash: 16172af7120fa952449f71d7c593a94c7f66d89e7c7a54591b07898e7980a599
---

# Elections and AI in 2024: Observations and learnings

Anthropic reviews its 2024 election-safety work, including banning campaign and election-interference uses, running multiple rounds of policy red-teaming, and directing voting-information queries to authoritative sources. Officially reported figures show election-related activity was under 0.5% of overall usage across products, rising to slightly above 1% in the weeks before the US election; Clio analysis indicated about two-thirds of election-week conversations asked Claude to explain political systems or analyze data. France's snap elections exposed knowledge-cutoff limitations, prompting the team to strengthen disclaimers in system prompts and the interface.

## Practical use

Provides design lessons for time-sensitive public-information services: combining policy red-teaming, usage-pattern analysis, authoritative-source guidance, and knowledge-cutoff notices to reduce user misunderstanding.

## Evidence and limitations

The data come from Anthropic's own products and analysis pipelines, and the all-products and Claude.ai-conversation metrics are not directly comparable. Low usage share and roughly one hundred platform enforcement actions cannot prove AI had no effect on election outcomes, nor quantify the causal effect of these measures.

[Source](https://www.anthropic.com/news/elections-ai-2024)
