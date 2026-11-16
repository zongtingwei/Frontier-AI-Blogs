---
article_id: b1e86b3a00b582fd0e07
source_content_hash: 2bf97c393adefb6d7ddff96dbe96fa82e2ea091b1526f1122fe48421e5364572
source_summary_hash: ff9dc76e5f932cf0a7df3e3d06eda876ebfe11dcabd7de46df73b9ce8cf6e5cf
generated_at: '2026-11-16T11:21:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Over 10 billion pieces of content have already been watermarked with
  SynthID.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:24+00:00'
  input_hash: c7f28c0458a299f5f9380e7bdad3b664db3843f591223936fbebca8bd47e94c7
---

# SynthID Detector: A Unified Portal for Text, Image, Audio and Video Watermark Detection

Google introduced SynthID Detector, a verification portal that scans uploaded text, images, audio or video for SynthID watermarks and highlights portions more likely to contain them, including audio segments and image regions. Google reported that more than 10 billion pieces of content had been watermarked with SynthID, covering outputs from models including Gemini, Imagen, Lyria and Veo. The portal was rolling out to early testers, alongside discussion of open-source text watermarking, a video watermarking collaboration with NVIDIA and a content verification partnership with GetReal Security.

## Practical use

The article provides journalists, media professionals and researchers with a reference workflow for checking SynthID watermarks and locating relevant segments, while illustrating how watermark embedding during generation can work with subsequent verification.

## Evidence and limitations

Detection targets SynthID watermarks and cannot identify all AI-generated content; an absence of detected watermarks does not establish human authorship. The article provides no false-positive rates, false-negative rates or quantitative results under different transformations, and portal access was still at an early stage.

[Source](https://blog.google/innovation-and-ai/products/google-synthid-ai-content-detector)
