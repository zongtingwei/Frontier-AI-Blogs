# Building self-improving tax agents with Codex

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

OpenAI and Thrive Holdings built Tax AI for accountants at Crete, chaining expert corrections, production traces, and custom evaluations into a Codex improvement loop for 1040 and 1041 tax return preparation. The company reports a pilot handling 7,000 tax forms, cutting preparation time by about a third, and the share of forms reaching 75% correct field completion rising from roughly a quarter to 86% in six weeks. Codex proposes code changes that evaluations validate, engineers handle releases, and accountants review final filings.

## Practical use

Offers a reusable improvement process for domain-specific agents: log field provenance and human corrections, turn recurring issues into tasks with explicit acceptance criteria, then run targeted and regression evaluations.

## Evidence and limitations

The data is self-reported from a partner project, and the different accuracy and completion metrics are not interchangeable. Automated improvement is limited to the document extraction and mapping layers, still depends on substantial engineering oversight and professional review, and does not amount to autonomous tax judgment.

[Source](https://openai.com/index/building-self-improving-tax-agents-with-codex)
