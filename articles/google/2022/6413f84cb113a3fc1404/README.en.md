# Flamingo: Handling Multimodal Tasks with a Single Few-Shot Visual Language Model

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-28

In a preprint, DeepMind introduces Flamingo, an 80-billion-parameter visual language model that accepts interleaved images, videos, and text as prompts and outputs language, adapting to new tasks from only a few task-specific examples without additional training. It inserts new architectural components between separately pretrained and frozen language and visual models, trains on large-scale multimodal data sourced only from the web, and starts from the 70-billion-parameter Chinchilla model. Across the 16 tasks studied, it outperformed previous few-shot approaches with as few as four examples per task and, in some cases, independently fine-tuned methods using substantially more task-specific data. It also demonstrates image captioning and multimodal dialogue, but ethical risks require further assessment before deployment.

## Practical use

Provides a unified model-design reference for few-shot image and video understanding, visual question answering, and multimodal dialogue, illustrating frozen pretrained components, prompt-based adaptation, and training without task-specific machine-learning annotations.

## Evidence and limitations

The findings come from officially reported results on 16 benchmarks and additional qualitative tests and do not establish effectiveness on every new task. Captioning related to gender and skin colour and toxicity checks with Google’s Perspective API produced only initial results; the authors explicitly call for careful evaluation of multimodal ethical risks before real-world deployment.

[Source](https://deepmind.google/blog/tackling-multiple-tasks-with-a-single-visual-language-model)
