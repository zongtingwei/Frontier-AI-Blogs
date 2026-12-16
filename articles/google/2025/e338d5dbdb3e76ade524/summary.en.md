---
article_id: e338d5dbdb3e76ade524
source_content_hash: 7172a8329872591e96b5be6f87125023ee9f90cacbe51061eeffcfac02e58a6a
source_summary_hash: 4daa1654f145da78007f3df4b4bf5e87284bc04c3d5a30ae736c7dc4505db123
generated_at: '2026-12-16T04:07:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "I estimate that a 2048 bit RSA integer could\n                   \
  \                               be factored in less than a week"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:50+00:00'
  input_hash: 514a91fccdd1848af69b8d61b460d092ea73da4b3291e0b9f6951ade2feb4fd9
---

# How to factor 2048 bit RSA integers with less than a million noisy qubits

A report (arXiv:2505.15917) by Craig Gidney of Google Quantum AI updates the author's 2019 estimate with Ekerå for quantum factoring of RSA-2048, cutting required physical qubits from 20 million to about 900,000 (reported publicly as 1 million for margin) and runtime from 8 hours to under a week. It combines approximate residue number arithmetic from Chevignard-Fouque-Schrottenloher 2024 (reducing modular multiplication to modular addition via small-prime sets and discrete-log precomputation), Ekerå-Håstad style period finding with about (0.5+ε)n input logical qubits, superposition masking to suppress approximation errors, and optimizations like windowing and deferred phase corrections. For a 2048-bit integer the logical cost is s=8, ℓ=21, ~6.5 billion Toffoli gates, and 1409 peak logical qubits; physically, assuming 0.1% uniform gate error, 1 μs surface code cycles, and 10 μs control response, it uses a hot surface code storage layout (1352 physical qubits per logical), yoked surface codes for cold storage (430 qubits), and magic state cultivation plus 8T-to-CCZ distillation across six factories, estimating ~12 hours per shot, 9.2 expected shots, and ~4.96 days total. The report claims a >100x reduction in Toffoli count versus CFS24.

## Practical use

Useful for understanding the latest resource estimates for the quantum threat to RSA-2048 and for planning post-quantum cryptography migration timelines. The report includes a runnable Python reference implementation and Zenodo data (Gid25); its approximate modular exponentiation algorithm, arithmetic optimizations, and surface code layout mock-up are directly useful for quantum algorithm resource estimation and fault-tolerant architecture research.

## Evidence and limitations

All results are theoretical cost estimates with simulation validation, not run on real quantum hardware. Costs depend on specific assumptions (nearest-neighbor square grid, 0.1% gate error, 1 μs surface code cycle, uniform depolarizing noise), and the success-rate analysis of approximate period finding partly relies on randomized assumptions (Assumptions 1 and 2) and numerical experiments; the author states the sub-week figure already includes conservative margin, and the report does not imply such a quantum computer exists today.

[Source](https://arxiv.org/pdf/2505.15917)
