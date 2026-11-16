# Formalizing Fermat’s Last Theorem in Lean: Claude’s Multi-Agent System Produces the First Computer-Checked Proof in 11 Days

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-04

The blog reports that a Claude multi-agent system worked largely autonomously for 11 days to produce the first end-to-end, computer-checked proof of Fermat’s Last Theorem, writing 13 million lines of Lean code and proving 30,300 theorems, of which 29,500 were used in the final proof. The proof follows Darmon, Diamond, and Taylor’s simplified version of Wiles’s proof, with human input limited to a few high-level instructions from Tianyi Peng; Kevin Buzzard reviewed it and confirmed that it used no assumptions beyond mathematical axioms. After early attempts failed, the team switched to the Prove2Me collaboration platform to maintain a theorem DAG, accelerate Lean compilation, and support retrieval and reuse, consuming approximately 6 billion output tokens from a general-purpose internal research model with capabilities roughly comparable to Claude Fable 5.1.

## Practical use

The article describes engineering methods for AI-driven formalization of complex mathematical proofs, including multi-agent collaboration, DAG-based task management, and compilation optimization, and explores how formal verification could help review mathematical work and check AI-generated mathematics. The complete proof and a walkthrough are publicly available on GitHub.

## Evidence and limitations

Lean automatically checks the proof’s correctness, but the article does not specify its formal peer-review status, and whether other models can reproduce the result remains unknown because an internal research model was used. Formalization does not replace a human-readable mathematical exposition.

[Source](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
