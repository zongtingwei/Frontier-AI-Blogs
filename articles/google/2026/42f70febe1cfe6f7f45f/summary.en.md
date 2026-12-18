---
article_id: 42f70febe1cfe6f7f45f
source_content_hash: da7a967a9d0ee90b54d637a6619b5635e12015992ec75b949e8de76b20735fb3
source_summary_hash: ffdb4647abb4ba0c26bbb0de592c5e5935146ca2e1fd00b80225ed0af6c96641
generated_at: '2026-12-18T02:35:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the first security proofs for the unmodified compiled code of a widely
  deployed cryptographic implementation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:36:08+00:00'
  input_hash: 43b073a50cb47759ca430c0b17cbbc6ee456081cc72409a38d512025e875e09a
---

# AlphaProof Code Technical Report: Formally Verifying Signal's Security at the Machine-Code Level

Google DeepMind's AlphaProof Code framework has humans and AI agents collaborate on writing security specifications in Lean, with autonomous agent teams producing machine-checked proofs, gatekeeper agents and comparator tools ensuring proofs match the frozen specification and use only standard axioms. The team applied the framework to the unmodified libsignal (v0.105.4, including spqr v1.6.0) AArch64 executable compiled by rustc (about 246,000 instructions), proving confidentiality, authenticity, forward secrecy, post-compromise security, and protection against harvest-now-decrypt-later attacks in both the computational and symbolic (Dolev–Yao) models. The proofs total roughly 4 million lines of Lean, the trust base is about 15,000 lines of Signal specification plus about 15,000 lines of Arm/Linux semantics, and human effort was about 20 person-weeks, spent only on guiding agents and writing/reviewing the specification. Specification fidelity was tested by replaying 4 historical vulnerabilities and injecting 17 synthetic and 46 independently written real vulnerabilities: of in-scope functional flaws that were triggerable, computational refinement proofs refuted 42, with an overall catch rate of 21/23 (91%).

## Practical use

A complete workflow for AI-agent-based security proofs at machine-code level over unmodified production compiled code: specification writing and review, AArch64 semantics modeling, separation-logic-based ProofLib proof tooling, the gatekeeper mechanism against specification gaming, and specification-fidelity evaluation via historical and injected vulnerabilities. The specification and proofs are open-sourced on GitHub and reusable for similar verification projects.

## Evidence and limitations

Proofs cover only the one-on-one session executable of libsignal v0.105.4, excluding group chats, multi-device, archived sessions, and timing side channels; post-quantum post-compromise security is not proved. The proofs assume hardware and Linux behavior matches the semantic model; the computational model constrains attackers to a word-RAM resource budget and relies on hardness assumptions for Curve25519 Gap-DH, XEdDSA, and Kyber1024 (with the second-version theorem idealizing HKDF as a random oracle); the symbolic model idealizes cryptographic primitives without quantifying collision probability; fixed device=1 and absence of ASLR are verification-environment settings. Specification correctness still requires human judgment, and the report notes the bottleneck has shifted from proofs to specifications.

[Source](https://deepmind.google/documents/36/Formal_Verification_of_Signal_6_1.pdf)
