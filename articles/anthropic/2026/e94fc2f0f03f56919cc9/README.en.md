# Formalizing Fermat's Last Theorem

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-04

Anthropic reports that Claude largely autonomously produced the first end-to-end computer-verified proof of Fermat's Last Theorem in about 11 days, writing roughly 13 million lines of Lean code and proving 30,300 theorems (with 29,500 ultimately used). The proof follows the simplified version of Wiles's proof by Darmon, Diamond, and Taylor. Multi-agent collaboration initially failed; success came after switching to the Prove2Me platform, which maintained a directed acyclic graph (DAG) of theorem statements, sped up Lean compilation, and supported retrieval and reuse of proved theorems. The effort consumed about 6 billion output tokens, relies only on Lean's three standard axioms, and a comparator confirmed consistency with the FLT statement in Mathlib.

## Practical use

Shows the engineering approach for large-scale AI-automated formalization of mathematical proofs (multi-agent collaboration, DAG task management, compilation optimization), usable as a reference architecture for formalization projects; the complete proof is open on GitHub for studying the Lean proof structure.

## Evidence and limitations

This is an officially self-reported result whose correctness rests on Lean checking rather than independent review; experimental conditions were not verified, and the claim that human input was limited to a few high-level instructions is the blog's description. The result does not imply all mathematical theorems can be formalized this quickly; generalizability to hard theorem verification remains speculative.

[Source](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
