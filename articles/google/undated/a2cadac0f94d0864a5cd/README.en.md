# Gemini Omni 1.2 Flash Model Card: Conversational Video Generation and Editing

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a9e0417b3f941e529f86d2a91d0ee07e6482b3871579e350b1f54cb205a6d1e7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-05

The model card describes Gemini Omni 1.2 Flash, a multimodal video generation and editing model built on Gemini Omni Flash. It accepts text, image, audio, and video inputs and outputs high-quality, high-resolution video with audio, supports conversational video editing, and claims to follow simple and complex instructions and simulate real-world physics. Distribution channels include the Gemini App, Google AI Studio, YouTube, Google Flow, Vertex AI, and the Gemini API; architecture, training data, hardware, software, known limitations, and safety policies are referenced from the Gemini Omni Flash model card. Safety measures include diverse synthetic captions during pretraining and production filters during post-training, with outputs watermarked via SynthID; the ability to modify people's voices is currently restricted. Frontier safety evaluation relies on Gemini 3.1 Pro and Gemini 3.7 Flash evaluations under the Frontier Safety Framework, which did not reach any Tracked or Critical Capability Levels (T/CCL), from which the report infers Gemini Omni 1.2 Flash is also unlikely to reach any T/CCL.

## Practical use

Readers can learn the input/output specifications, distribution channels, the restricted status of voice modification in video editing, and the indirect inference logic of the frontier safety assessment, plus mitigations like SynthID watermarking, as of the report's time.

## Evidence and limitations

Architecture, training data, hardware, known limitations, acceptable use, and safety evaluation methods are all carried over from the Gemini Omni Flash model card, with no independent details provided here. The frontier safety conclusion is extrapolated from evaluations of Gemini 3.1 Pro and Gemini 3.7 Flash and is an inference rather than a direct evaluation of this model's capabilities; no specific evaluation figures are given.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Omni-Flash-Model-Card.pdf)
