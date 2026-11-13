# Reverse engineering Claude's CVE-2026-2796 exploit

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-06

The article reverse-engineers the exploit Claude Opus 4.6 generated for the patched Firefox vulnerability CVE-2026-2796, explaining how missing WebAssembly boundary type checks enable type confusion. Execution traces show the model building exploit capability from existing test cases and ultimately achieving code execution in a minimal JavaScript shell. The team made about 350 attempts to explore whether success was possible, and stresses the result only holds in a test environment with some browser defenses removed.

## Practical use

Offers security researchers a case study of how model exploit capability forms, and shows evaluations should distinguish vulnerability discovery, exploit construction, and defeating full browser defenses.

## Evidence and limitations

This is not a full sandbox-escape exploit chain; testing supplied vulnerability materials, a verifier, and varied prompts, and only a few of many attempts succeeded, so it doesn't imply the model can reliably attack normally configured browsers.

[Source](https://www.anthropic.com/research/exploit)
