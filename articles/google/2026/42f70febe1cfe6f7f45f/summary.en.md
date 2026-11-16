---
article_id: 42f70febe1cfe6f7f45f
source_content_hash: de5882fa16ce56cc4fb93e45113fb384b59eb632dd01156fb0c2d03838f0319a
source_summary_hash: d71ad30ebc87ab9c5eb0d57ad9ecfa9b5146e797ab7cb86ecaa1e1195bced698
generated_at: '2026-11-16T15:49:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we used to prove key security properties of libsignal, the Signal protocol's
  reference
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: a015af9938ebe71023f3e1fba2699e799f386917f6b91983773bbffeec5438f9
---

# AlphaProof Code: Verifying Signal's Security at the Machine-Code Level

A technical report introduces AlphaProof Code, a multi-agent AI framework for formal specification and verification, used to prove key security properties of libsignal (v0.105.4, with spqr v1.6.0), the reference implementation of the Signal protocol, at the AArch64 machine-code level. The framework includes a human-in-the-loop Lean specification agent, ~7,532 lines of Lean encoding AArch64 user-mode Linux semantics (467 instructions, 31 syscalls), and autonomous proof agents whose proofs are only accepted after passing the Lean kernel and matching approved specification copies (checked by gatekeeper and comparator tools). The verified target is the libsignal-cli executable statically compiled with official rustc 1.98.1, with low-level cryptographic primitives idealized via hook contracts; the ~6.5 million lines of Lean proofs rest on ~26,000 lines of trusted specifications and AArch64 semantics, with about 18,000 lines requiring human reading. Ten theorems are proved in the Dolev–Yao symbolic model (using DyLean), covering forward secrecy, post-compromise security, handshake authentication and KCI resistance, and handshake confidentiality against a quantum attacker who later breaks DH; a concrete advantage bound for bounded classical adversaries is given in the computational model (Theorem 2). A five-person team completed the work in four weeks using agents driven by models such as Gemini 4 Carbon and Claude Opus 5.5, with the authors themselves writing no proof code; specification strength was tested by reintroducing two historically fixed bugs and proving they violate the symbolic security theorems.

## Practical use

Readers can learn how multi-agent AI compressed formal verification from decades of expert effort to weeks, including specification writing and review, machine-code semantics construction, proof-team organization (40–80 agents running 24–72 hours), the gatekeeper/amendment mechanisms preventing specification weakening, and full symbolic and computational protocol proofs in Lean. The Lean development is open source, allowing reuse of its AArch64 semantics and specification engineering practices.

## Evidence and limitations

Results apply only to this specific build and runtime environment of libsignal-cli (single-threaded, statically linked, fixed clock, coins-file randomness, ~39 hook routines, keygen unverified); cryptographic primitive security is assumed, not proven. The computational model covers only bounded classical adversaries (the bound fails at ~25,000 messages per session or many long sessions); symbolic theorems exclude computational confidentiality, SPQR post-quantum self-healing, group chats and multi-device, threading/signals/dynamic linking are unmodeled, AArch64 semantics soundness is only tested against Unicorn and Sail rather than proven, and applicability to Signal's official Android/iOS apps depends on trusting behavioral equivalence across execution environments.

[Source](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)
