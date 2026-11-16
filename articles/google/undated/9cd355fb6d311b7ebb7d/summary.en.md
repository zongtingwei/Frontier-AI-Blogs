---
article_id: 9cd355fb6d311b7ebb7d
source_content_hash: 3ee616ba315e30b16b4e5fe680b3afaa5c272ac161d2bf28bbbf24cb073dde05
source_summary_hash: ac772d481429c56345d08a0da60668f064488bfb51ebf2c3221103869bd7e331
generated_at: '2026-11-16T15:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: specializes in reasoning critical for robotics, including visual, spatial,
  and temporal understanding
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:43+00:00'
  input_hash: b886894a17d1324f2b0e58c956c1b3f4a1332d49fa537a6bdc816ee6e81d0a0b
---

# Gemini Robotics-ER 2 Model Card

The report introduces Gemini Robotics ER (Embodied Reasoning) 2, a vision-language model with enhanced spatial, temporal, and physical reasoning, built on Gemini 3.5 Flash and trained on Gemini 3.5 training data plus datasets related to embodied reasoning tasks. Inputs support interleaved text, image, video, and audio with a context window up to 128k; output is text up to 64K tokens. It was trained on Google TPUs with a JAX and ML Pathways software stack, and is distributed via Google AI Studio, the Gemini API, and the Gemini Enterprise Agent Platform (private preview). It focuses on robotics-related reasoning, including visual, spatial, and temporal understanding, tool orchestration, and success detection for physical agents; evaluation and safety evaluation results point to Figures 1-4 and 5 in the release post, and the report itself lists no specific numbers.

## Practical use

Useful for quickly learning the model's input/output specs, architecture basis, training hardware and software stack, distribution channels, and intended and prohibited uses in robotics scenarios (e.g., safety-critical areas like healthcare and transportation).

## Evidence and limitations

The report provides no specific evaluation figures or known-limitation details, which must be obtained from the release post and the Gemini 3.5 Flash model card. Use must comply with the terms of service, and the model may not be used in safety-critical applications where failure could cause death, personal injury, or property damage.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-ER-2-Model-Card.pdf)
