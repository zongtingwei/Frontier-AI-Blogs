# Introducing AlphaProof Code: a breakthrough in verifying complex software at depth

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

Google DeepMind's AlphaProof Code is a multi-LLM agentic framework combining human experts and AI for formal verification. Experts and models collaboratively translate Signal's security goals into mathematical specifications reviewed item by item; agents powered by Gemini Carbon generate over six million lines of Lean proof code, which Lean mechanically checks, with humans reviewing only about 1% of flagged regions. The company reports the verification took four weeks, is the first implementation-level formal verification of a widely deployed cryptographic protocol, and validated the system by reinjecting two known real vulnerabilities into an isolated version to confirm it can prove vulnerable code insecure.

## Practical use

Shows how AI agents can compile a production-grade cryptographic protocol implementation into Lean theorems and automatically prove security properties, including the concrete division of labor for specification, proof generation, and compressing human review to about 1%. Open verification artifacts and a technical paper allow reuse of the method.

## Evidence and limitations

Results are company-reported and specific to Signal's particular code and pre-set security properties; the vulnerability tests covered only two known, already-fixed vulnerabilities in an isolated environment. Extension to medical device firmware, grid software, and other systems remains future work and is unproven.

[Source](https://deepmind.google/blog/introducing-alphaproof-code)
