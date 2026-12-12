# Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/6989fea1add97b62d8567b27a0394ba3e0fbffb7c48cdbdfc12ed410c1d7f954.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The Qwen-SVG technical report describes a multimodal generation system that uses executable code as a unified representation for vision, language, and audio. CodeImage renders static images as SVG paths and gradients, CodeVideo describes motion with CSS keyframes and animateTransform, CodeLanguage typesets text or draws calligraphy glyph outlines as paths, and the newly proposed CodeAudio uses a modified discrete cosine transform (MDCT, 2N window length, N hop, 64ms window/32ms hop at 16kHz) stored in custom <audio> and <cosine> tags with frame timestamps, frequency-bin indices, quantized coefficients, and gains (e.g., the q9 profile maps quantized values -9 to 9 onto coefficient magnitudes), with a JavaScript renderer reconstructing waveforms via overlap-add. On this representation, the system unifies nine task types as conditional code generation, including text-to-code language/image/video/audio, pixel image/video to code video, and text- or reference-image-driven joint audio-video generation. Results are shown as examples, such as converting a guitar photo to vector paths and generating keyframe animation of a ship translating 560 pixels from a still frame; the report claims the pure code representation removes inter-modal representational gaps and is interpretable.

## Practical use

Useful for understanding how editable code (SVG/CSS/custom audio tags) can uniformly express multimodal generation tasks, plus details of CodeAudio's MDCT encoding, gain control, and JavaScript decode/synthesis; it serves as a methodological reference for vector graphics generation, interpretable multimodal representation, and code-based audio-video synthesis.

## Evidence and limitations

The report relies mainly on examples, without systematic quantitative benchmarks, baseline comparisons, or user studies; rendering is constrained by SVG/CSS capabilities and mostly shows stylized cartoon and object-level scenes. Audio is a lossy parametric approximation with no objective reconstruction-quality metrics reported, and the claimed effectiveness of the unified generation paradigm is the authors' view.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen-SVG/main/Qwen-SVG-tech-report.pdf)
