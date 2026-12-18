---
article_id: 32d654a60eb0624662af
source_content_hash: ff5555cd521bb8e68b88d08b572a61d9cc484e343af19a92afedbf3daaef12f4
source_summary_hash: 0b8de49057f88d39a35eafb8ed39209b6e07a34e2da609e7eedf35349d84fa2b
generated_at: '2026-12-18T02:48:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our model learns these concepts after only five demonstrations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:53+00:00'
  input_hash: b770e313ac2c8e9c4b3f6f334e2ececc6927adca99aa3183a72865c178dff451
---

# Learning concepts with energy functions

OpenAI's blog describes an energy-based model that represents concepts as energy functions E(x,a,w), where x is a world state, a an attention mask, and w a concept conditioning vector, built on a relational network architecture. The same network can both recognize concepts (by modifying the attention mask) and generate them (by moving entity positions). The model learns concepts like near, above, between, and closest expressed over 2D point sets from just 5 demonstrations, and transfers concepts learned in a 2D particle environment to a 3D physical robot environment without retraining.

## Practical use

Shows the concrete method of modeling concepts with energy functions—zero energy when the concept holds, high energy otherwise—and a single network supporting both generation and recognition, which can inform few-shot concept learning and cross-domain transfer designs.

## Evidence and limitations

Results come from 2D particle experiments and the 3D robot environment described in the blog; concepts are limited to simple visual, spatial, proximity, and temporal relations. Integration with decision-making policies and richer 3D environments had not yet been explored, and the blog lists these as future work.

[Source](https://openai.com/index/learning-concepts-with-energy-functions)
