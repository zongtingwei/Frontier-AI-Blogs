# Tools for Building a Golden Library of Mathematics: Lean Formalization of Quantum Topology

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-23

Mathematician David Jordan collaborated with Anthropic, using Claude Opus 5.5, Opus 5.6, and Fable 5.2 to formalize quantum topology into a Lean codebase containing 421 pinnacle results (385 landmark theorems and 36 open conjectures), 24,957 definitions, and roughly 77 million lines of Lean code. The blog describes specialized tools with roles such as cataloger, author, referee, and auditor, and notes failure modes of LLM natural-language proofs—citation distortion, mid-proof errors, and assertion of unproven claims—while the Lean kernel mechanically verifies proofs, though definition drift and 'hollowing out' (theorems that are trivially true due to contradictory assumptions yet useless) are hard to detect. Sampling found that about 1% of sampled theorems and definitions across six external AI-generated libraries had major or severe errors.

## Practical use

Explains the workflow of large-scale AI-assisted formal mathematics: using test facts, retention tests, non-degenerate examples, and planted errors to check definition fidelity, and faithfulness scores plus referee mechanisms to prevent definition drift—a directly useful reference for researchers and engineering teams using LLMs to assist Lean formalization.

## Evidence and limitations

The audit results for 11 external libraries were flagged by tools and not yet human-confirmed; the account is a self-reported project experience from the collaboration blog, and the two-week compilation outcome is specific to quantum topology and cannot be directly generalized; the open conjectures reported differ in nature from proven theorems.

[Source](https://www.anthropic.com/research/tools-for-a-golden-library)
