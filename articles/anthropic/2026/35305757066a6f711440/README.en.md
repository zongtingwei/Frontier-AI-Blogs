# Previewing the Model Hardware Standard

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-27

The article introduces the Model Hardware Standard (MHS) research preview, which lets AI agents coordinate instruments with programmable interfaces via MCP, command line, or API by standardizing drivers, device discovery, and natural-language instructions. Early partner cases covered protein quantification, qPCR, microscopy imaging, and quantum laser control; reported results include roughly a threefold speedup in dose-response experiments and a 99.3% automated success rate on a specific laser lock-recovery task. The team plans to open-source it after further safety evaluation and notes that physical reasoning still requires expert supervision.

## Practical use

Provides a concrete reference for lab equipment integration: unify device semantics and safety constraints, and solidify exploratory operations into deterministic, repeatable scripts.

## Evidence and limitations

Results come from early partner projects and cannot be extrapolated as performance guarantees for all devices or experiments. At the time it was not open-sourced, does not support hardware without programmable interfaces, and physical failures may still require expert identification and handling.

[Source](https://www.anthropic.com/news/model-hardware-standard-research-preview)
