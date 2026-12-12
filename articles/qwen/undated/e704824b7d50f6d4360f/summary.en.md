---
article_id: e704824b7d50f6d4360f
source_content_hash: cfbb4ef4d6355dce09f3c156612a7414e2c81bdbecf96b00a23c16b44d83acbd
source_summary_hash: 35e0ff4f84184000d39966f037a194270a84eda9b9e8fe3308f9b16898ca5e67
generated_at: '2026-12-11T03:20:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we introduce Qwen-SVG, which unifies vision, language, and audio generation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:18+00:00'
  input_hash: daf4b45c26c3eef32ea030c53608644689c5ae3959cb315a254eda8576961759
---

# Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation

The Qwen-SVG technical report describes a multimodal generation system that uses executable code as a unified representation for vision, language, and audio. CodeImage renders static images as SVG paths and gradients, CodeVideo describes motion with CSS keyframes and animateTransform, CodeLanguage typesets text or draws calligraphy glyph outlines as paths, and the newly proposed CodeAudio uses a modified discrete cosine transform (MDCT, 2N window length, N hop, 64ms window/32ms hop at 16kHz) stored in custom <audio> and <cosine> tags with frame timestamps, frequency-bin indices, quantized coefficients, and gains (e.g., the q9 profile maps quantized values -9 to 9 onto coefficient magnitudes), with a JavaScript renderer reconstructing waveforms via overlap-add. On this representation, the system unifies nine task types as conditional code generation, including text-to-code language/image/video/audio, pixel image/video to code video, and text- or reference-image-driven joint audio-video generation. Results are shown as examples, such as converting a guitar photo to vector paths and generating keyframe animation of a ship translating 560 pixels from a still frame; the report claims the pure code representation removes inter-modal representational gaps and is interpretable.

## Practical use

Useful for understanding how editable code (SVG/CSS/custom audio tags) can uniformly express multimodal generation tasks, plus details of CodeAudio's MDCT encoding, gain control, and JavaScript decode/synthesis; it serves as a methodological reference for vector graphics generation, interpretable multimodal representation, and code-based audio-video synthesis.

## Evidence and limitations

The report relies mainly on examples, without systematic quantitative benchmarks, baseline comparisons, or user studies; rendering is constrained by SVG/CSS capabilities and mostly shows stylized cartoon and object-level scenes. Audio is a lossy parametric approximation with no objective reconstruction-quality metrics reported, and the claimed effectiveness of the unified generation paradigm is the authors' view.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen-SVG/main/Qwen-SVG-tech-report.pdf)
