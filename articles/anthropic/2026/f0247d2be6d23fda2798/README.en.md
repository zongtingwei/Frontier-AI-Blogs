# The Components of Agent Memory: Memory Notes, Wikis, and a Dreaming Mechanism

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

The blog describes Anthropic's layered memory for Claude agents: transcript logs, in-session memory notes, memory representations such as wikis, and context injection. A 'dreaming' mechanism lets the agent reflect on logs during idle time to correct errors, build wikis, and consolidate notes. Reported evaluations: on CL-Bench database tasks memory substantially raised scores (Opus 5 from 0.564 to 0.828); in Pokémon Red, Fable 5 with compact memory (10 files, 4 badges) far outperformed Sonnet 3.7's voluminous records (413 files, 1 badge); on Stainless's ~350k-file corpus, 128 dreaming sessions lifted scores on 25 questions from 13% to 48%, and search plus wiki reached 61%.

## Practical use

Offers concrete components and evaluation ideas for designing agent memory systems: when to write memories and how dreaming corrects erroneous notes and builds wikis, plus the finding that strong models should get freedom rather than fixed rules (a 'only record failures' rule reduced Opus 5's gain by 0.234).

## Evidence and limitations

Results come from specific benchmarks (CL-Bench, Pokémon Red, Stainless internal corpus, Harvey LAB) and are officially self-reported. Wikis showed no benefit on single-document retrievable tasks and can bloat beyond the source text; dreaming requires extra compute, and when to build memories and how to keep them updated remain open questions.

[Source](https://www.anthropic.com/research/components-of-agent-memory)
