# AlphaProof Code Technical Report: Formally Verifying Signal's Security at the Machine-Code Level

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/4a6394f5cd30b02f2027fd6e7d32cca36329ac650113eaad8a897e472a13517e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-10

Google DeepMind's AlphaProof Code framework has humans and AI agents collaborate on writing security specifications in Lean, with autonomous agent teams producing machine-checked proofs, gatekeeper agents and comparator tools ensuring proofs match the frozen specification and use only standard axioms. The team applied the framework to the unmodified libsignal (v0.105.4, including spqr v1.6.0) AArch64 executable compiled by rustc (about 246,000 instructions), proving confidentiality, authenticity, forward secrecy, post-compromise security, and protection against harvest-now-decrypt-later attacks in both the computational and symbolic (Dolev–Yao) models. The proofs total roughly 4 million lines of Lean, the trust base is about 15,000 lines of Signal specification plus about 15,000 lines of Arm/Linux semantics, and human effort was about 20 person-weeks, spent only on guiding agents and writing/reviewing the specification. Specification fidelity was tested by replaying 4 historical vulnerabilities and injecting 17 synthetic and 46 independently written real vulnerabilities: of in-scope functional flaws that were triggerable, computational refinement proofs refuted 42, with an overall catch rate of 21/23 (91%).

## Practical use

A complete workflow for AI-agent-based security proofs at machine-code level over unmodified production compiled code: specification writing and review, AArch64 semantics modeling, separation-logic-based ProofLib proof tooling, the gatekeeper mechanism against specification gaming, and specification-fidelity evaluation via historical and injected vulnerabilities. The specification and proofs are open-sourced on GitHub and reusable for similar verification projects.

## Evidence and limitations

Proofs cover only the one-on-one session executable of libsignal v0.105.4, excluding group chats, multi-device, archived sessions, and timing side channels; post-quantum post-compromise security is not proved. The proofs assume hardware and Linux behavior matches the semantic model; the computational model constrains attackers to a word-RAM resource budget and relies on hardness assumptions for Curve25519 Gap-DH, XEdDSA, and Kyber1024 (with the second-version theorem idealizing HKDF as a random oracle); the symbolic model idealizes cryptographic primitives without quantifying collision probability; fixed device=1 and absence of ASLR are verification-environment settings. Specification correctness still requires human judgment, and the report notes the bottleneck has shifted from proofs to specifications.

[Source](https://deepmind.google/documents/36/Formal_Verification_of_Signal_6_1.pdf)
