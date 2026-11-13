# Wiz migrates a 50,000-line codebase with Claude Code, achieving 2x performance gains

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Wiz used Claude Code to migrate a 50,000-line Python PDF library to Go, unifying parsing implementations across environments and removing sandbox overhead. The team reports the migration took about twenty hours, ten each for development and testing; early in production about 1% of results still differed, then were iteratively fixed by extracting sanitized structured information. The article says the new implementation at least doubled production processing speed, and describes a subsequent fastText migration.

## Practical use

Shows concrete practices for large cross-language migrations combining boundary tests, gradual rollout, and sanitized diagnostics, useful for engineering teams handling sensitive data.

## Evidence and limitations

Time, performance, and efficiency figures are company-reported; estimates that manual migration would take two to three months and yield 20-30x improvements are estimates, not controlled benchmark results.

[Source](https://claude.com/customers/wiz)
