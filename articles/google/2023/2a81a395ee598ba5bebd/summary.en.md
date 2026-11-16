---
article_id: 2a81a395ee598ba5bebd
source_content_hash: fb10c58a2519ecf8ec0ef28f05f4d22e0e9f7ce01b593a428dae0891f979b68b
source_summary_hash: bd1359abb9a31c15d97ff4d7fc71f17d075c49e5b7531e3870815dd5e9a4c73a
generated_at: '2026-11-16T11:12:03+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: New foundation agent learns to operate different robotic arms, solves
  tasks from as few as
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:03+00:00'
  input_hash: 670a57cbfd81d50765b0760192b9dabe5693341ea483e7e0b17daf0d893d92e1
---

# RoboCat Learns Across Robotic Arms Using Self-Generated Data

The blog introduces RoboCat, based on the multimodal model Gato and trained on image-and-action sequences from multiple real and simulated robotic arms. It fine-tunes on human demonstrations and generates additional data through an average of 10,000 practice attempts. It can learn a new task from as few as 100 demonstrations; after 1,000 demonstrations, it achieved an 86% success rate picking up gears with a three-fingered gripper. Training on more diverse tasks more than doubled its initial 36% success rate on previously unseen tasks.

## Practical use

It offers a concrete workflow for studying cross-arm transfer, adaptation from limited demonstrations, and self-generated training data, with potential to reduce human supervision and real-world data collection.

## Evidence and limitations

These are the experiments reported in the blog. The 86% result concerns a specific new arm with 1,000 demonstrations, while the doubled success rate uses 500 demonstrations per unseen task. The experiments do not establish reliability for arbitrary robots, open environments, or long-term autonomous operation.

[Source](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent)
