# Large-Scale Online Deanonymization with Language Models: Linking Identities Across Platforms and Time

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/52a00ebac5b577fb7faa70e9ac458c2b5e3de3fd53b8aa58a811cd3ae1374b18.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-25

The report evaluates language models' ability to link anonymous accounts to real identities using unstructured public text and introduces ESRC, a framework combining feature extraction, semantic retrieval, candidate reasoning, and confidence calibration, with verifiable datasets constructed by removing direct identifiers from public accounts and splitting user records by community or time. In open-web experiments, agents correctly identify 226 of 338 Hacker News users, achieving 67% recall and 90% precision; human assessment judges nine of 33 selected scientist interviews correctly identified, although the identity matches cannot be fully verified. In closed candidate sets, LinkedIn-to-Hacker News matching improves recall at 99% precision from a traditional baseline's 0.1% to 45.1%, while matching across Reddit movie communities reaches 2.8%; in a temporal evaluation separated by one year, with 5,000 queries and 10,000 candidates, the full pipeline achieves 67.3% and 38.4% recall at 90% and 99% precision respectively, but main experiments assume every query has a true match, artificial anonymization and splits of the same account may overestimate real anonymous users' identifiability, and million-scale results are extrapolations.

## Practical use

The study can inform reidentification-risk assessments before releasing interview transcripts or community records, particularly checks for residual semantic links after names and account identifiers are removed; stage-by-stage ablations and recall at fixed precision help compare privacy-evaluation methods. It proposes access rate limits, scraping detection, bulk-export restrictions, and model-abuse monitoring as potential mitigations.

## Evidence and limitations

Users with publicly linked accounts may disclose more personal information, splitting one account does not replicate genuinely anonymous accounts across platforms, and opaque training data prevents adequate separation of memorization from reasoning. Performance with large candidate pools is only roughly extrapolated, analysis under extremely low prior probabilities of a match does not cover the strongest ranking-and-calibration pipeline, mitigations lack experimental validation, and unreleased matching code and processed data limit independent reproduction.

[Source](https://arxiv.org/pdf/2602.16800)
