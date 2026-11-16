---
article_id: e338d5dbdb3e76ade524
source_content_hash: 51667ad8e43cf48a405ae1d6167bb29a1dc580ca2bf8088cf3045ae6f9bdc843
source_summary_hash: 172406acd89e2359409f8ccb5a6b2474dcd3222e54982cd831fab84eeea2e43d
generated_at: '2026-11-16T15:49:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: be factored in less than a week by a quantum computer with less than
  a million noisy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:51+00:00'
  input_hash: f1f722172e136d8634403e1292e28b1cc317d08b43f4c7585fba1b76cc0b1dd0
---

# How to factor 2048-bit RSA integers with less than a million noisy qubits

A technical report by Craig Gidney of Google Quantum AI updates the estimated cost of factoring RSA-2048 with a quantum computer: the 2019 estimate with Ekerå (20 million noisy qubits, 8 hours) is reduced to about 900,000 physical qubits (reported as under a million), at the cost of a runtime of roughly a week. The approach combines approximate residue number arithmetic (CFS 2024), Ekerå-Håstad period finding, superposition masking, windowed lookup tables, yoked surface code cold storage, and magic state cultivation. For n=2048 this requires about 6.5 billion Toffoli gates, about 1409 logical qubits (1537 including idle hot patches), about 12 hours per shot, an expected 9.2 shots, for a total of about 4.96 days, under the same assumptions as prior work (0.1% uniform gate error, 1 microsecond surface code cycle, 10 microsecond control response, nearest-neighbor square grid, uniform depolarizing noise). The author argues another order-of-magnitude reduction is unlikely under these assumptions, and cites NIST's migration report recommending deprecation by 2030 and disallowing vulnerable systems by 2035.

## Practical use

Useful for understanding the current lowest published cost estimate for quantum factoring of RSA-2048 and its technical underpinnings (approximate residue arithmetic, yoked surface codes, magic state cultivation), informing post-quantum crypto migration planning. Appendices provide a reference Python implementation and Zenodo code assets for reproducing the logical cost accounting.

## Evidence and limitations

The results are theoretical cost estimates and circuit layouts, not experimental implementations; some steps rest on not fully proven assumptions (e.g., random search finding low-modulus-bias prime sets, masking failure rates estimated as 1/(1-S)), and some success-rate conclusions are extrapolated from Monte Carlo experiments on small N. Costs are sensitive to physical assumptions and not directly comparable to studies using different cost models (e.g., active volume architectures), and the author notes detailed analysis of cold storage under high load is left to future work.

[Source](https://arxiv.org/pdf/2505.15917)
