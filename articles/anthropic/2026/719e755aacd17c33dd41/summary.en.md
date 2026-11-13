---
article_id: 719e755aacd17c33dd41
source_content_hash: 0756137e3331a8f58a716d3afb2ce592d84ae4f3a381b730888b9c6f5853f355
source_summary_hash: f1abeab566b9b6fec6cb6643cc85b8c6f261f97cd1e4ecd05fcccc45cb862a0b
generated_at: '2026-11-13T10:47:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Without skills, Claude’s ability to answer analytics questions accurately
  didn’t exceed 21% on our evals.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 09e40c4259cd3475fd1d8ca0d6088cabd30550de1e996d077f48f1ef5b6e837a
---

# How Anthropic enables self-service data analytics with Claude

The article attributes the main errors in self-service analytics to ambiguity between business concepts and data entities, stale documentation, and retrieval failures, and describes an internal setup combining authoritative datasets, a semantic layer, paired knowledge and process skills, and continuous validation. Anthropic reports 95% of business analytics queries are automated with roughly 95% overall accuracy, and internal evals show accuracy rising from no more than 21% to over 95% after adding skills. It emphasizes keeping data models and skill documentation in sync, checking effectiveness via ablations, source attribution, and user corrections.

## Practical use

Gives data teams a concrete build order: first govern metrics and data sources, then set up a small set of evals and knowledge routing, then add review, monitoring, and automated maintenance where it pays off.

## Evidence and limitations

The figures come from Anthropic's internal business and evals and should not be read as expected accuracy for other organizations; the authors explicitly note offline evals do not equal live performance, and plausible-but-uncorrected errors remain an unsolved problem.

[Source](https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude)
