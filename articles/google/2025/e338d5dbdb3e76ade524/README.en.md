# How to factor 2048-bit RSA integers with less than a million noisy qubits

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/6a430815085bd029846ae7e6ebc96a147a78faf43f6286110f5a2a8f391fa3f9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-09

A technical report by Craig Gidney of Google Quantum AI updates the estimated cost of factoring RSA-2048 with a quantum computer: the 2019 estimate with Ekerå (20 million noisy qubits, 8 hours) is reduced to about 900,000 physical qubits (reported as under a million), at the cost of a runtime of roughly a week. The approach combines approximate residue number arithmetic (CFS 2024), Ekerå-Håstad period finding, superposition masking, windowed lookup tables, yoked surface code cold storage, and magic state cultivation. For n=2048 this requires about 6.5 billion Toffoli gates, about 1409 logical qubits (1537 including idle hot patches), about 12 hours per shot, an expected 9.2 shots, for a total of about 4.96 days, under the same assumptions as prior work (0.1% uniform gate error, 1 microsecond surface code cycle, 10 microsecond control response, nearest-neighbor square grid, uniform depolarizing noise). The author argues another order-of-magnitude reduction is unlikely under these assumptions, and cites NIST's migration report recommending deprecation by 2030 and disallowing vulnerable systems by 2035.

## Practical use

Useful for understanding the current lowest published cost estimate for quantum factoring of RSA-2048 and its technical underpinnings (approximate residue arithmetic, yoked surface codes, magic state cultivation), informing post-quantum crypto migration planning. Appendices provide a reference Python implementation and Zenodo code assets for reproducing the logical cost accounting.

## Evidence and limitations

The results are theoretical cost estimates and circuit layouts, not experimental implementations; some steps rest on not fully proven assumptions (e.g., random search finding low-modulus-bias prime sets, masking failure rates estimated as 1/(1-S)), and some success-rate conclusions are extrapolated from Monte Carlo experiments on small N. Costs are sensitive to physical assumptions and not directly comparable to studies using different cost models (e.g., active volume architectures), and the author notes detailed analysis of cold storage under high load is left to future work.

[Source](https://arxiv.org/pdf/2505.15917)
