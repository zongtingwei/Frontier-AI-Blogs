---
article_id: afb3f994b65f5b7d43a7
source_content_hash: ec05b9c375a409d46c6a05762eabee0badeaad70434aa491b169a8f3b4909200
source_summary_hash: 2982b3c6cee348b589563aa067bdbe217880a71b578ad4f8019fb53d4b08fa4a
generated_at: '2026-11-13T10:50:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: After this training phase, the learned policy works on the real robot
  without any fine-tuning.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: b9ed0c854d74debf2339f8ecff9e45948bb777e0f34d271d89ee9ec6db7d0b89
---

# Learning Dexterity

The article describes Dactyl, which trains in simulation with randomized physics and visual conditions and then controls a real robot hand to manipulate objects without real-world fine-tuning. The system combines fingertip positions and three RGB cameras with separate vision and control networks. In the cube experiments, randomization with vision estimation achieved a median of 11.5 consecutive successes (13 under motion-tracking conditions), versus 0 for the non-randomized motion-tracking version, supporting sim-to-real transfer for this task.

## Practical use

Offers concrete references for robotics research on domain randomization, decoupled perception and control, memory networks, and hardware timing debugging, and demonstrates validating transfer through physical experiments.

## Evidence and limitations

Validation is limited to a specific robot hand and object reorientation task, with weaker performance on the sphere. The new prism used a retrained policy, so the results cannot be read as a single policy generalizing directly to arbitrary objects.

[Source](https://openai.com/index/learning-dexterity)
