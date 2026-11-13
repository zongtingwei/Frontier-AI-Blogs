# Clio: A System for Privacy-Preserving Insights into Real-World AI Use

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-12

Clio uses Claude to extract conversation attributes, cluster them semantically, and build hierarchical summaries, analyzing real-world usage through abstraction and aggregation with minimum-cluster-size thresholds and privacy checks. In an analysis of one million conversations from Claude.ai free and Pro users, web and mobile app development exceeded 10%, learning and teaching exceeded 7%, and business strategy and operations approached 6%. The post also shows uses for detecting coordinated abuse and identifying false negatives and false positives in safety classifiers.

## Practical use

A methodological reference for post-deployment usage research and safety monitoring, especially for exploring population-level patterns beyond predefined risk categories and pinpointing where classifiers need improvement.

## Evidence and limitations

The sample reflects Claude.ai's specific user base and does not represent all AI use. Privacy protections can miss things, and authorized safety teams can review accounts further, so it is not fully untraceable; the article states Clio outputs were not then directly used to automate punishments.

[Source](https://www.anthropic.com/research/clio)
