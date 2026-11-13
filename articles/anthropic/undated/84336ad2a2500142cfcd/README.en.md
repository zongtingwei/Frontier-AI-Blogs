# Möbius Bridge: Improving Single-Key Recovery Attacks on 7-Round AES Through S-box Algebraic Structure

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/0857732bb46795de3d14a9df403a5537b4f06c0bf924e0dcb7d9f23ec22cf7ad.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes a "Möbius bridge" that exploits the AES S-box's inversion-followed-by-affine-transformation structure over GF(2^8) to construct affine-invariant fingerprints, eliminating enumeration of the penultimate-round key byte u5[0] in a meet-in-the-middle attack on 7-round AES-128; relative to DFJ13, characterized by 2^105 chosen plaintexts, 2^99 time, and a 9-byte key guess, online key guesses fall from 2^96 to 2^88, a factor of 256. Power-sum-ratio I(m,n) and chi-normalized fingerprints, together with packed power tables, DDT Gray-code traversal, and S-box caching, reduce estimated attack time to 2^89.3–2^91.4 depending on accounting conventions, with a balanced variant achieving max(D,T,M)=2^96.3. Validation includes fingerprint collision-entropy measurements on 3×10^9 samples, enumeration of 2^32 wrong keys, a Lean proof bounding chi-star orbit collisions, successful end-to-end recovery in 50/50 trials on the reduced cipher SR(7,2,2,6), and 50/50 end-to-end trials on actual AES under two relaxed assumptions; the authors state that Claude Mythos Preview autonomously discovered the core technique and humans verified it.

## Practical use

The report describes updated complexity bounds for 7-round AES-128 meet-in-the-middle attacks and two concrete fingerprint constructions that eliminate a key-byte guess. Its combination of numerical experiments, end-to-end tests on a reduced cipher, and Lean formal proofs offers a validation methodology for attacks that cannot be executed in full, relevant to cryptanalysis and LLM-assisted research.

## Evidence and limitations

The improvement applies to the single-key, 7-round AES-128 setting, and the full attack requires roughly 2^105 plaintexts and at least 2^89 time, precluding practical end-to-end execution; end-to-end validation instead uses a known key to preconstruct true table entries and to select a reference message, while complexity counts S-box lookups at 160 per encryption and measured CPU-cycle gains are approximately one bit smaller. Wrong-key randomization relies on heuristic assumptions, the Lean theorem covers only full 256-bit orbits under a uniform distribution and not the truncated 13-byte key, and the account of LLM-assisted discovery is the authors' own claim.

[Source](https://assets.claude.com/c88771e1bf5ee8885349eed05e5484c0e5f7e02b.pdf)
