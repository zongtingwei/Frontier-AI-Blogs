---
article_id: 32d654a60eb0624662af
source_content_hash: 7c9df53093015f5f1ce47fde8eaee519db636fe5e662eb6e982c32a2db18cbf9
source_summary_hash: a6b6f047e39e799e433009b703d5b35031a541eddf9a26aff4a4a1a0ed331625
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Models perform better when they can share experience between learning
  to generate concepts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 6972555c3a8c7e5bb53cdbe9b5741919dcc7fc8eebdbb963447570bbdae88ad7
---

# Learning concepts with energy functions

The article introduces a method using a unified energy function to recognize and generate concepts, taking world states, attention masks, and concept vectors as input and learning relations such as spatial arrangement and quantity of 2D entities from typically five demonstrations. Experiments showed that jointly training recognition and generation improved performance on both tasks, with signs of transfer from recognition-only learning to generation; concepts learned in a 2D particle environment were also applied to tasks in a 3D physics-based robot environment without retraining in the new environment.

## Practical use

A reference for few-shot concept learning and cross-environment transfer, especially for studying how a single state-preference representation can connect recognition, generation, and different action spaces.

## Evidence and limitations

Evidence mainly comes from structured 2D tasks and a 3D physics-based robot environment, with no validation on real physical robots reported. Richer concepts, integration with active decision-making, and language understanding remain future directions.

[Source](https://openai.com/index/learning-concepts-with-energy-functions)
