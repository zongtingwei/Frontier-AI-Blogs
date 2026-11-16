# SynthID Detector: A Unified Portal for Text, Image, Audio and Video Watermark Detection

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-20

Google introduced SynthID Detector, a verification portal that scans uploaded text, images, audio or video for SynthID watermarks and highlights portions more likely to contain them, including audio segments and image regions. Google reported that more than 10 billion pieces of content had been watermarked with SynthID, covering outputs from models including Gemini, Imagen, Lyria and Veo. The portal was rolling out to early testers, alongside discussion of open-source text watermarking, a video watermarking collaboration with NVIDIA and a content verification partnership with GetReal Security.

## Practical use

The article provides journalists, media professionals and researchers with a reference workflow for checking SynthID watermarks and locating relevant segments, while illustrating how watermark embedding during generation can work with subsequent verification.

## Evidence and limitations

Detection targets SynthID watermarks and cannot identify all AI-generated content; an absence of detected watermarks does not establish human authorship. The article provides no false-positive rates, false-negative rates or quantitative results under different transformations, and portal access was still at an early stage.

[Source](https://blog.google/innovation-and-ai/products/google-synthid-ai-content-detector)
