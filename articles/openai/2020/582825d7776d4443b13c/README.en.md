# Jukebox: Generating Music and Vocals with Multiscale Discrete Codes

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/278979a4e05318007625ea64bf4ddfc611f7742d7e51c9c01a9cd1969b43a8bf.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2020-04-30

Jukebox directly generates raw audio containing vocals by independently training three VQ-VAEs to compress audio into discrete codes at factors of 8, 32, and 128, modeling the top-level sequence with a sparse-attention Transformer and progressively upsampling it; resetting rarely used code vectors mitigates codebook collapse, while a multiresolution spectral loss preserves mid- and high-frequency information. The study collects 1.2 million songs with lyrics and metadata, limits the final lyrics-conditioned model to primarily English-language songs, and uses a 5-billion-parameter top-level prior and 1-billion-parameter upsampling models conditioned on artist, genre, timing, and lyrics to generate several minutes of music or continue existing audio through sliding windows. The authors' manual assessments of coherence, musicality, diversity, and novelty identify recognizable vocals and relatively stable local style, while reconstruction ablations on 5,000 held-out audio clips show top-level spectral convergence changing from −8.3 dB in the full model to −6.3 dB without spectral loss; these reconstruction metrics do not measure whole-song quality, and samples still contain noise and lack long-term structures such as repeated choruses.

## Practical use

The report provides a research reference for hierarchical raw-audio generation, discrete compression, and lyrics conditioning. Its ablations help compare compression ratios, codebook capacity, and reconstruction fidelity, while continuation examples illustrate exploring different musical developments from recorded excerpts.

## Evidence and limitations

Generation quality is supported mainly by the authors' listening assessments and selected samples, without standardized listener evaluation, and the roughly 24-second top-level context does not establish mastery of complete song structure. The final model's language scope is limited by English training data, artist conditioning can override cross-genre control, and at the time of the report, generating top-level codes for one minute of audio took about one hour, followed by approximately eight hours of upsampling.

[Source](https://arxiv.org/pdf/2005.00341)
