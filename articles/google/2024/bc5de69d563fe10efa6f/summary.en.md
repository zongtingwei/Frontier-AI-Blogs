---
article_id: bc5de69d563fe10efa6f
source_content_hash: 959d716b99fc05ecc567d7623dd7fbd72839a947011f932693863e5b64569c27
source_summary_hash: 0e899fb618b64b3749c573ec60767d2cb9a738bc7bbcc367f54f9f7108736d8d
generated_at: '2026-11-16T11:05:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It requires 100x fewer simulated demonstrations to learn how to solve
  a task in simulation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:48+00:00'
  input_hash: 33991ab25ec2a2d3e61c88afdc7bcc90475b29d5dceb1159d7b41746ce8f1015
---

# Advances in Robot Dexterity: ALOHA Unleashed and DemoStart

The blog presents two robot dexterity systems. ALOHA Unleashed, built on the ALOHA 2 bi-arm teleoperation platform, uses human demonstration data and a diffusion-based action prediction method (similar to Imagen) to teach a two-armed robot tasks like tying shoelaces, hanging shirts, and repairing another robot. DemoStart trains a multi-fingered hand with reinforcement learning and progressive curricula in the MuJoCo simulator, requiring about 100x fewer simulated demonstrations than real-world learning; it achieved over 98% success across simulation tasks, 97% on real-world cube reorientation and lifting, and 64% on a plug-socket insertion task.

## Practical use

Robotics practitioners can study the concrete approaches to bimanual imitation learning and sim-to-real transfer (domain randomization, progressive curricula), along with measured results on the DEX-EE three-fingered hand and ALOHA 2 hardware.

## Evidence and limitations

Success rates are specific to the tasks and hardware reported (DEX-EE, ALOHA 2) and do not represent general dexterity; the blog itself acknowledges robots remain far from human-level grasping generality.

[Source](https://deepmind.google/blog/advances-in-robot-dexterity)
