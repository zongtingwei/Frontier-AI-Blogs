---
article_id: d46d4e6059eb12e4c6ee
source_content_hash: 09d33af9bb03089ba733ed5fd65814c13629fa0a0915a2182dbc9ddbaa59d607
source_summary_hash: 4e60b48a6808d6aa55c829e57e148d325412e659c3601be505491c7ca514c006
generated_at: '2026-11-16T11:06:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini Robotics more than doubles performance on a comprehensive generalization
  benchmark compared to other state-of-the-art
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:09+00:00'
  input_hash: e8c2c4bbd6cf648a7d44d79cb22eb9e06883498311ab4cd76f0319d43981c4ed
---

# Gemini Robotics and Gemini Robotics-ER: Bringing AI into the Physical World

The blog introduces two models built on Gemini 2.0: Gemini Robotics, a vision-language-action (VLA) model with physical actions as an output modality to directly control robots, and Gemini Robotics-ER, which enhances spatial understanding and embodied reasoning for roboticists to connect with their own low-level controllers. The blog states Gemini Robotics more than doubles performance on a comprehensive generalization benchmark versus other state-of-the-art VLA models, handles new objects, instructions and environments, offers steerability and fine dexterity (e.g., origami folding, packing a snack into a Ziploc bag); it was trained primarily on the ALOHA 2 bi-arm platform and also adapts to Franka arms and Apptronik's Apollo humanoid. Gemini Robotics-ER achieves a 2x-3x success rate over Gemini 2.0 in end-to-end settings.

## Practical use

Understand the three-pillar framing for VLA models (generality, interactivity, dexterity), multi-embodiment adaptation, and how Gemini Robotics-ER interfaces with low-level safety controllers; also includes the ASIMOV dataset for evaluating semantic safety in embodied AI.

## Evidence and limitations

Performance figures are self-reported from the official tech report; partnerships with Apptronik, Agile Robots, Boston Dynamics and others are collaborations and trusted-tester arrangements; the blog is an announcement without real-world deployment or commercial results.

[Source](https://deepmind.google/blog/gemini-robotics-brings-ai-into-the-physical-world)
