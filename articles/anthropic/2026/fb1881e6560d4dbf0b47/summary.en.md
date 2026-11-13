---
article_id: fb1881e6560d4dbf0b47
source_content_hash: 8ca76ac1d0ca9d5b25ec6094fac8a2ef5d1c5068cb1d4f3b5badb49ba8c4cea9
source_summary_hash: 1090957ddd92e4750fb952e80c2e9393ea1e99a3d19fe3ddd58abb8d291fc906
generated_at: '2026-11-13T10:55:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A scheduled task runs every Sunday evening, prompting Claude to read
  the previous week's review
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: 62ca975497b39e60c117e7a6315d296c67f7f5040bfd8c33bf4df84454e275c4
---

# How Anthropic's marketing operations team uses Claude Cowork to automate reporting and campaign builds

The article describes two Claude Cowork workflows used by Anthropic's marketing operations team: scheduled data gathering to produce weekly reports and executive slide decks, and dispatching campaign requests to complete cross-platform configurations. Ian used preparation, number-checking, and action-item skills to compress a weekly reporting process that previously took up to two days into at most two hours; Annabel set up an independent audit agent that tests signup pages and confirmation emails. Both continuously write error-correction feedback into their skills and retain manual verification and pre-publication review.

## Practical use

Provides a reusable implementation structure: scheduled skills for task dispatch, specialized skills for execution, an independent instance for acceptance checking, and report figures traceable to verified sources.

## Evidence and limitations

The efficiency figures come from a single internal company case and depend on existing connectors, data quality, and ongoing maintenance; the independent audit agent still requires human review and does not mean the processes run reliably without supervision.

[Source](https://claude.com/resources/articles/how-anthropics-marketing-operations-team-uses-claude-cowork-to-automate-reporting-and-campaign-builds)
