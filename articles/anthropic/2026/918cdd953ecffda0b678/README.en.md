# Claude Reveals ECDSA Curve Origins

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-16

Anthropic reports that in October 2026, using an internal research model, Claude determined within under half an hour that the seeds of the NIST P-192, P-224, P-256, P-384, and P-521 curves were not hashes of rumored phrases but outputs of the C library lrand48 pseudorandom generator initialized with Unix timestamps; for example, P-256 corresponds to the 1,842nd iteration candidate. The official report also says Claude used lrand48's top-bit-clearing property and LLL lattice basis reduction to recover truncated PRNG state, and explained that the P-192 base point and some ANSI X9.62 example curve base points came from the FreeLIP random number generator.

## Practical use

Gives the long-sought answer to a decades-old question about the origin of the ECDSA standard curve seeds, along with concrete techniques (weak PRNG output signatures and lattice reduction for recovering truncated PRNG state); the blog includes CC0 public-domain code reproducing the seeds and some base points.

## Evidence and limitations

The company states the finding is not a cryptographic break or curve weakness and is a retrospective explanation rather than a new attack. The B-163 binary curve seed, the base points of P-224, P-256, P-384, and P-521, and the selection criteria for some skipped candidate curves remain unexplained.

[Source](https://www.anthropic.com/research/ecdsa-curve-origins)
