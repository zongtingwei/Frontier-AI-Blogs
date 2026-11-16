---
article_id: 6413f84cb113a3fc1404
source_content_hash: 20c7d798c244b96a992b7174d9292bc6e62ed5cb1f664a7816ad7857c7d0b80f
source_summary_hash: 861ad66488fb81e8ea06c3e28b6399a4b491ff0ce0d7846480fff00058a29dda
generated_at: '2026-11-16T11:12:36+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: On the 16 tasks we studied, Flamingo beats all previous few-shot
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:36+00:00'
  input_hash: cd47d414fb378f8ce0a78064de2174fb23c8497b008ba3b54e4b9e560e4a2c7a
---

# Flamingo: Handling Multimodal Tasks with a Single Few-Shot Visual Language Model

In a preprint, DeepMind introduces Flamingo, an 80-billion-parameter visual language model that accepts interleaved images, videos, and text as prompts and outputs language, adapting to new tasks from only a few task-specific examples without additional training. It inserts new architectural components between separately pretrained and frozen language and visual models, trains on large-scale multimodal data sourced only from the web, and starts from the 70-billion-parameter Chinchilla model. Across the 16 tasks studied, it outperformed previous few-shot approaches with as few as four examples per task and, in some cases, independently fine-tuned methods using substantially more task-specific data. It also demonstrates image captioning and multimodal dialogue, but ethical risks require further assessment before deployment.

## Practical use

Provides a unified model-design reference for few-shot image and video understanding, visual question answering, and multimodal dialogue, illustrating frozen pretrained components, prompt-based adaptation, and training without task-specific machine-learning annotations.

## Evidence and limitations

The findings come from officially reported results on 16 benchmarks and additional qualitative tests and do not establish effectiveness on every new task. Captioning related to gender and skin colour and toxicity checks with Google’s Perspective API produced only initial results; the authors explicitly call for careful evaluation of multimodal ethical risks before real-world deployment.

[Source](https://deepmind.google/blog/tackling-multiple-tasks-with-a-single-visual-language-model)
