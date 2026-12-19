---
article_id: 365b999051a41b2bb6bf
source_content_hash: 38e942429105cd4fbb90f71768abbafc3d22d12aa19a3aeb8c020b2ab4786944
source_summary_hash: 49823d5ab5abbb6e475cfaf754cbab7031ba5044f1929003b42c6fc3c3ad1cfa
generated_at: '2026-12-19T06:35:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: thinking with images in their chain-of-thought, which is achieved by
  transforming
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:21+00:00'
  input_hash: 736b8272d8c73bb8c0fbac47bd382693bbce42f703dd5493529192c395808f4a
---

# Thinking with Images

The blog describes how OpenAI's o3 and o4-mini are the first to 'think with images' in their chain-of-thought: the models can call image-processing tools such as cropping, zooming, and rotating on user-uploaded images, natively combining visual and textual reasoning without a separate specialized model. OpenAI reports that the models beat their predecessors on multimodal benchmarks including MMMU, MathVista, CharXiv, VLMs are Blind, and V*, reaching 95.7% accuracy on V*. The blog also lists three limitations: overly long reasoning chains, basic perception errors, and inconsistent results across repeated attempts.

## Practical use

Useful for understanding typical use cases for visual reasoning models at the time (e.g., uploading photos of problems for step-by-step explanations, or locating the root cause of build errors from screenshots) and for seeing multimodal benchmark scores. The explicitly listed limitations serve as a reference checklist when evaluating the reliability of image-reasoning models.

## Evidence and limitations

The information reflects the April 2025 release; o3 and o4-mini have since been removed from ChatGPT and deprecated in the API. Benchmark results are officially self-reported, and some results were updated on April 16, 2025 due to a system prompt change; the examples were all produced by o3, and performance on multimodal benchmarks does not necessarily equal real-world effectiveness.

[Source](https://openai.com/index/thinking-with-images)
