# Claude is competitive with humans in (some) cyber competitions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-09

Anthropic reports on having Claude compete in seven cybersecurity competitions: it placed in the top 25% in several events and top 3% globally in PicoCTF, but solved no challenges in PlaidCTF or DEF CON qualifiers. Parallel running and autonomous tool access let it solve easier tasks quickly, while longer runs exposed failure modes such as context filling with terminal animations and drifting off-task after summarization. The authors conclude that automating simple attacks may pressure defenders, but sustained autonomous defense remains limited by memory and context.

## Practical use

Provides a reference for designing security capability evaluations closer to real conditions, highlighting how tool setup, sustained run time, dynamic adversaries, and unusual inputs affect agent performance.

## Evidence and limitations

In some defensive events Claude faced fewer attacks and did not need to protect certain physical devices human teams faced; tooling and human intervention were not uniform, and competition rankings do not directly translate to real-world offensive or defensive capability.

[Source](https://www.anthropic.com/research/cyber-competitions)
