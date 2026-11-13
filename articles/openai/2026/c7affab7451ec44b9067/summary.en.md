---
article_id: c7affab7451ec44b9067
source_content_hash: 716c1fdeee54557e9c5046c5cbca7b931dfe47f5945e39a4f4646b55ff1101a9
source_summary_hash: a3827d27336bb6ffade0ea6131793012fabc3c5ee13255a8ee5d35ba5f272dc9
generated_at: '2026-11-13T10:56:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Engineers remain responsible for architecture, product decisions, and
  shipping.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 28f3ed54653edd7126e77787bd79c553e3eabbf41dff1f691d1c32d4e9a20806
---

# Building self-improving tax agents with Codex

OpenAI and Thrive Holdings built Tax AI for accountants at Crete, chaining expert corrections, production traces, and custom evaluations into a Codex improvement loop for 1040 and 1041 tax return preparation. The company reports a pilot handling 7,000 tax forms, cutting preparation time by about a third, and the share of forms reaching 75% correct field completion rising from roughly a quarter to 86% in six weeks. Codex proposes code changes that evaluations validate, engineers handle releases, and accountants review final filings.

## Practical use

Offers a reusable improvement process for domain-specific agents: log field provenance and human corrections, turn recurring issues into tasks with explicit acceptance criteria, then run targeted and regression evaluations.

## Evidence and limitations

The data is self-reported from a partner project, and the different accuracy and completion metrics are not interchangeable. Automated improvement is limited to the document extraction and mapping layers, still depends on substantial engineering oversight and professional review, and does not amount to autonomous tax judgment.

[Source](https://openai.com/index/building-self-improving-tax-agents-with-codex)
