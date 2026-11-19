# Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/7e8099df8ed6d326f5dff3592fa9228c6b3470811f06931c0c9187d2cd3a2a72.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes a WaveNet-style autoencoder: a temporal encoder infers time-distributed latent codes from raw audio waveforms, and an autoregressive WaveNet decoder uses these codes as per-layer conditioning to reconstruct audio without external conditioning, capturing longer temporal structure. It also releases the NSynth dataset, containing 306,043 notes from 1,006 instruments, each a 4-second monophonic clip at 16 kHz, with annotations for acoustic source, instrument family, and pitch/velocity qualities. After training, the model outperformed a spectral baseline (log power spectrogram magnitude with Griffin-Lim phase reconstruction) convolutional autoencoder on reconstruction: a classifier trained on WaveNet reconstructions achieved 79.6% pitch accuracy versus 46.9% for the baseline and 91.6% on original audio. Linear interpolation in embedding space produced new sounds blending two instrument timbres, and embeddings drove the decoder to generalize reconstruction to note sequences longer than three seconds. Training with pitch conditioning partially disentangled pitch from timbre: with embeddings below 512 dimensions, linear pitch classifier accuracy dropped by up to 65-75% relative, and the baseline model could generate C major chords spanning two octaves from a single embedding with different pitch conditions.

## Practical use

Readers can learn the specific architecture and training details of the WaveNet autoencoder, the composition and annotation format of the NSynth dataset, and evaluation methods for audio reconstruction and interpolation quality based on classification accuracy and CQT 'Rainbowgram' visualizations, providing a reference for audio generative model design and evaluation.

## Evidence and limitations

The autoencoder is limited by training audio chunk length and cannot fully capture global context; the report states overcoming this remains an open problem, and 8-bit mu-law encoding introduces low-frequency distortion. The timbre interpolation and pitch conditioning experiments were limited to single-note data, qualitative conclusions relied on the authors' listening judgments, and results are self-reported by the authors.

[Source](https://arxiv.org/pdf/1704.01279)
