---
article_id: a2cadac0f94d0864a5cd
source_content_hash: 55908021e696d74ae26f78507cdce96dba4bd4c2392feed9c211c22ceea7db7f
source_summary_hash: c74b1e760ac7384b0e4cf124c615c13f593a0fd888bab663ff804386755102e1
generated_at: '2026-11-26T01:47:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini Omni 1.2 Flash does not have meaningful new capabilities or
  material increases in
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-30T05:43:17+00:00'
  input_hash: f8963d4b012fcbfc6846e632508bcefe90e6ecb23e736548aeb0cfa2d920743b
---

# Gemini Omni 1.2 Flash Model Card: Conversational Video Generation and Editing

The model card describes Gemini Omni 1.2 Flash, a multimodal video generation and editing model built on Gemini Omni Flash. It accepts text, image, audio, and video inputs and outputs high-quality, high-resolution video with audio, supports conversational video editing, and claims to follow simple and complex instructions and simulate real-world physics. Distribution channels include the Gemini App, Google AI Studio, YouTube, Google Flow, Vertex AI, and the Gemini API; architecture, training data, hardware, software, known limitations, and safety policies are referenced from the Gemini Omni Flash model card. Safety measures include diverse synthetic captions during pretraining and production filters during post-training, with outputs watermarked via SynthID; the ability to modify people's voices is currently restricted. Frontier safety evaluation relies on Gemini 3.1 Pro and Gemini 3.7 Flash evaluations under the Frontier Safety Framework, which did not reach any Tracked or Critical Capability Levels (T/CCL), from which the report infers Gemini Omni 1.2 Flash is also unlikely to reach any T/CCL.

## Practical use

Readers can learn the input/output specifications, distribution channels, the restricted status of voice modification in video editing, and the indirect inference logic of the frontier safety assessment, plus mitigations like SynthID watermarking, as of the report's time.

## Evidence and limitations

Architecture, training data, hardware, known limitations, acceptable use, and safety evaluation methods are all carried over from the Gemini Omni Flash model card, with no independent details provided here. The frontier safety conclusion is extrapolated from evaluations of Gemini 3.1 Pro and Gemini 3.7 Flash and is an inference rather than a direct evaluation of this model's capabilities; no specific evaluation figures are given.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Omni-Flash-Model-Card.pdf)
