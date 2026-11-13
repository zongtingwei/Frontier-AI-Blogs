# BrowseComp: A Difficult Benchmark for Browsing Agents' Persistent Search Abilities

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/8de2e7a024b43ff7fbab29e0bb6dbdc131ad07206e6c186c2122502d69477760.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-04-16

BrowseComp contains 1,266 questions constructed by humans working backward from known facts to create multiple constraints, requiring short, stable, evidence-backed answers; questions were screened for difficulty using existing models, simple searches, and some timed human attempts, then scored by a model for semantic equivalence to reference answers, emphasizing factual judgment, persistent browsing, and search-strategy adjustment. Reported accuracy was 0.6% for GPT-4o without browsing, 1.9% with browsing, 9.9% for o1, and 51.5% for Deep Research; of 1,255 questions attempted by humans, 29.2% were reported solved, and 86.4% of those answers matched the references, so the human reported solve rate is not directly equivalent to model accuracy. More computation per browsing attempt improved performance, as did generating 64 candidates per question and applying majority voting, confidence weighting, or highest-confidence selection, with the last performing best; however, browsing models still had substantial confidence-calibration errors, and Deep Research had been trained on this type of task, so results must be interpreted in that context and cannot directly establish everyday query performance or long-form research report quality.

## Practical use

The benchmark can compare browsing agents' ability to find obscure facts, combine multiple clues, and adjust search paths, while measuring returns from browsing budgets and repeated sampling. Its short-answer scoring design also provides a reference for building retrieval evaluations that are easy to verify.

## Evidence and limitations

The questions deliberately emphasize difficult retrieval rather than the distribution of real user queries, and do not evaluate long-answer organization, clarification of user needs, or multimodal interaction. Constructing questions backward from known facts cannot guarantee that references cover every valid answer, model scoring depends on those references, and the human participants were not professional investigators, so their results do not establish an upper bound on human ability.

[Source](https://arxiv.org/pdf/2504.12516)
