---
article_id: d0817155767aa3ab4345
source_content_hash: 79a742ccb5b64816416ca2c3eb05c361e7f1239d011567c6624bc49cfc158ad0
source_summary_hash: 0800f4c1daab1796bb373c059832a47d5527ca4e4653c2b7552daaf74872e09a
generated_at: '2026-11-13T10:42:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Together, these optimizations reduced the number of gates in the decoder
  by a factor of 12
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: f659532cf66af5641b4472fc5f01fba76bceffaef9ebeb0a5957f36165faa065
---

# Designing more efficient quantum circuits with Claude

The research had Claude Mythos 5 optimize eight classes of foundational quantum computing modules within a feedback loop of circuit generation, correctness checking, and resource scoring. The model derived a reversible divsteps method that requires no saved branch history and validated key conclusions with numerical tests and Lean, producing designs that span different qubit and gate count tradeoffs. It also switched to Berlekamp-Massey decoding, reconstructed temporary information, and configured storage according to allowed error rates, cutting DQI decoder gate counts to about one-twelfth of previous schemes.

## Practical use

Demonstrates an optimization workflow suited to codifiable, verifiable research problems with clearly defined costs, and offers algorithmic references for intermediate state reconstruction in reversible computing and space-time resource tradeoffs.

## Evidence and limitations

The results are mainly circuit designs and resource estimates, not demonstrated speedups on actual quantum hardware, and some designs tolerate roughly a one-in-ten-thousand failure rate. The research included initial task design and occasional human expansion prompts, and jointly optimizing an entire machine remains a concept.

[Source](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
