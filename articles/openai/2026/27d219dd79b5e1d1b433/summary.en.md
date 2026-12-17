---
article_id: 27d219dd79b5e1d1b433
source_content_hash: 05a728a0deb16072cf98b507cf42b9a7dd3bacf077004c769d2f6e9ed53aec8c
source_summary_hash: 50cfe437659025baef9a1f1780c686a34c6fad9b3b715c137412565b029cec15
generated_at: '2026-12-17T05:41:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Codex found more than 10 cases, or roughly 22% of the incidents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:30+00:00'
  input_hash: 058f43ae65b047a8c40b1859bc925babaa19c307222fdee079b236955a862fad
---

# Datadog uses Codex for system-level code review

Datadog's AI DevX team integrated Codex into every pull request on its large repository for automated review, and validated it with an incident replay framework. When replaying PRs tied to historical incidents, Codex surfaced more than 10 cases (roughly 22% of reviewed incidents) where engineers confirmed the feedback would have been helpful, more than other tools evaluated. At the time, over 1,000 engineers used it daily, and Codex could catch interactions with unchanged modules, test gaps from cross-service coupling, and API contract changes with downstream risk.

## Practical use

Offers a method for deploying AI review agents in large distributed-system codebases: pilot first to gather engineer feedback, then objectively validate with historical incident replay—a useful reference for designing AI code review and evaluation workflows.

## Evidence and limitations

The data comes from Datadog's own corporate account and internal evaluation of OpenAI Codex; incident replay results rest on a small sample of historical incidents from a single company, so this is not independent third-party verification.

[Source](https://openai.com/index/datadog)
