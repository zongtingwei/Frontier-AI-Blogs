# WaveNet: A Generative Model for Raw Audio

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/8cc5d189c0cbed8b2da8177ce20b3fe50fa32eb105d699b86859eec71b4ba64e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-09-19

WaveNet is an autoregressive generative model that directly models raw audio waveforms by factoring the joint probability into per-sample conditionals. It uses dilated causal convolutions (dilations 1,2,4,...,512 stacked cyclically) for exponentially growing receptive fields with few layers, gated activation units, residual and skip connections, and µ-law companding to quantize audio into 256 classes for softmax modeling. It supports global conditioning (e.g., speaker ID) and local conditioning (e.g., linguistic features), plus a separate context stack for longer dependencies. TTS experiments used Google North American English (24.6 hours) and Mandarin Chinese (34.8 hours) single-speaker data with a 240 ms receptive field; in subjective MOS tests, WaveNet with linguistic features and F0 conditioning scored 4.21 and 4.08, significantly better than LSTM-RNN parametric (3.67/3.79) and HMM unit-selection (3.86/3.47) baselines, closing the gap to natural speech by 51% and 69%. A single multi-speaker model trained on VCTK (109 speakers, 44 hours) could switch voices via one-hot speaker conditioning; music experiments used roughly 200 hours of MagnaTagATune and 60 hours of YouTube piano data, producing often harmonious but long-range-inconsistent clips; speech recognition with dual-loss training achieved 18.8 PER on TIMIT.

## Practical use

It explains the core technical details of direct waveform modeling—causal convolutions, stacked dilated convolutions, µ-law quantization, and global/local conditioning—along with quantitative comparisons of then state-of-the-art TTS naturalness and experimental setups (data sizes, receptive fields, evaluation procedures), useful as a reference for audio generative architecture design and subjective evaluation methods.

## Evidence and limitations

The report was published in 2016 and reflects conditions at the time. The MOS values come only from specific training datasets and test sentences (100 sentences each for English and Mandarin, crowdsourced blind tests with 8 subjects per stimulus) and cannot be generalized to other languages or data; multi-speaker generation without text conditioning lacks long-range coherence (roughly 300 ms receptive field, remembering only 2–3 phonemes); music generation shows second-scale fluctuations in style, timbre, and volume, and quantitative evaluation is difficult; the 18.8 PER on TIMIT is a small-dataset phoneme recognition result that does not represent large-scale ASR performance; generation speed is not detailed in the report, and per-sample autoregressive sampling is inherently slow.

[Source](https://arxiv.org/pdf/1609.03499)
