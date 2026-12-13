---
article_id: 918cdd953ecffda0b678
source_content_hash: 8d27dfc89e7a2fbbf32fd00c735ee9de24052b491a8637955d7da115207e765d
source_summary_hash: 1988cd3274bf5e1e137dbb615a256b56c6be13e467bcb85c41006768d55f24f8
generated_at: '2026-12-13T12:40:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: None of them were the results of any hash algorithm at all
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:20+00:00'
  input_hash: 57bf7b97c0e834ac53f925bce7b7a290f85f45275470b86026b43b458d5df218
---

# Claude Reveals ECDSA Curve Origins

Anthropic reports that in October 2026, using an internal research model, Claude determined within under half an hour that the seeds of the NIST P-192, P-224, P-256, P-384, and P-521 curves were not hashes of rumored phrases but outputs of the C library lrand48 pseudorandom generator initialized with Unix timestamps; for example, P-256 corresponds to the 1,842nd iteration candidate. The official report also says Claude used lrand48's top-bit-clearing property and LLL lattice basis reduction to recover truncated PRNG state, and explained that the P-192 base point and some ANSI X9.62 example curve base points came from the FreeLIP random number generator.

## Practical use

Gives the long-sought answer to a decades-old question about the origin of the ECDSA standard curve seeds, along with concrete techniques (weak PRNG output signatures and lattice reduction for recovering truncated PRNG state); the blog includes CC0 public-domain code reproducing the seeds and some base points.

## Evidence and limitations

The company states the finding is not a cryptographic break or curve weakness and is a retrospective explanation rather than a new attack. The B-163 binary curve seed, the base points of P-224, P-256, P-384, and P-521, and the selection criteria for some skipped candidate curves remain unexplained.

[Source](https://www.anthropic.com/research/ecdsa-curve-origins)
