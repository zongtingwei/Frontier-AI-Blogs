# Qwen-SVG: Unified Vision, Language, and Audio Generation via Pure Code Representation

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

The Qwen-SVG framework encodes images, video, text, and audio into a single SVG code file: visuals use <path> and <linearGradient> for shapes and lighting, video uses <animateTransform> and CSS keyframes for animation, text uses <text> or stroke paths, and audio stores quantized cosine coefficients from MDCT transforms in a <cosine> element, synthesized by a JavaScript decoder. Examples include a tea scene, a butterfly animation, Chinese and English calligraphy, and speech reconstruction, with one speech sample rebuilding 73,168 samples in 107 lines of code.

## Practical use

The downloadable SVG source files can be viewed in a browser to see how code renders images, animations, subtitles, and decoded audio; the audio section details parameters like 16 kHz sampling, 64 ms window length, and 32 ms frame shift, useful for understanding code as a unified multimodal representation.

## Evidence and limitations

The blog is an official technical introduction with curated demo examples; the authors acknowledge SVG's expressive power is limited and Qwen-SVG cannot yet capture all real-world complexity, making it a preliminary exploration with no systematic comparison against other generation methods.

[Source](https://qwen.ai/blog?id=qwen-svg)
