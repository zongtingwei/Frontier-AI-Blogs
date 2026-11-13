---
article_id: 582825d7776d4443b13c
source_content_hash: c9ba4aabc8a11f4ce0b5099997ea19d6dc1aae5b65bf57c64f9162becb7d4ec6
source_summary_hash: a5d03b854cda981adc95514d5ef018b82ff8e33972330c5405bb24849d078f02
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We first train three separate VQ-VAE models with different temporal
  resolutions.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 892deed3eca8cfd9e5b4f3d848886e9324a960ef59a86efe77c5e1909a8e53b7
---

# Jukebox: Generating Music and Vocals with Multiscale Discrete Codes

Jukebox directly generates raw audio containing vocals by independently training three VQ-VAEs to compress audio into discrete codes at factors of 8, 32, and 128, modeling the top-level sequence with a sparse-attention Transformer and progressively upsampling it; resetting rarely used code vectors mitigates codebook collapse, while a multiresolution spectral loss preserves mid- and high-frequency information. The study collects 1.2 million songs with lyrics and metadata, limits the final lyrics-conditioned model to primarily English-language songs, and uses a 5-billion-parameter top-level prior and 1-billion-parameter upsampling models conditioned on artist, genre, timing, and lyrics to generate several minutes of music or continue existing audio through sliding windows. The authors' manual assessments of coherence, musicality, diversity, and novelty identify recognizable vocals and relatively stable local style, while reconstruction ablations on 5,000 held-out audio clips show top-level spectral convergence changing from −8.3 dB in the full model to −6.3 dB without spectral loss; these reconstruction metrics do not measure whole-song quality, and samples still contain noise and lack long-term structures such as repeated choruses.

## Practical use

The report provides a research reference for hierarchical raw-audio generation, discrete compression, and lyrics conditioning. Its ablations help compare compression ratios, codebook capacity, and reconstruction fidelity, while continuation examples illustrate exploring different musical developments from recorded excerpts.

## Evidence and limitations

Generation quality is supported mainly by the authors' listening assessments and selected samples, without standardized listener evaluation, and the roughly 24-second top-level context does not establish mastery of complete song structure. The final model's language scope is limited by English training data, artist conditioning can override cross-genre control, and at the time of the report, generating top-level codes for one minute of audio took about one hour, followed by approximately eight hours of upsampling.

[Source](https://arxiv.org/pdf/2005.00341)
