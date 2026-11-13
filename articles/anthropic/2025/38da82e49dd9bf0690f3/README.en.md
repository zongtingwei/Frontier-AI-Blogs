# Making Claude a better electrical engineer

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-12

The article describes Anthropic's collaboration with Diode to improve Claude's ability to generate Zener reference circuit designs from chip documentation, targeting datasheet detail omissions, schematic misreads, and language usage errors. The team used a custom testbench expressing electrical requirements to provide training feedback and folded the improvements into models like Sonnet 4.5; in blind comparisons against Opus 4.1 and Sonnet 4, Diode engineers preferred Sonnet 4.5's designs 80% of the time.

## Practical use

Shows how to convert specialized tasks into evaluable training objectives, particularly the approach of judging designs by electrical constraints rather than fixed component lists.

## Evidence and limitations

Results reflect expert preference on a specific toolchain and reference design task; the article does not state the test set size and reports no fabrication, measured performance, or reliability validation of circuits.

[Source](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)
