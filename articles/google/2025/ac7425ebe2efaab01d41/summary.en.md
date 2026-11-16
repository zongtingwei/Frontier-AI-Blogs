---
article_id: ac7425ebe2efaab01d41
source_content_hash: e309ce3c4efe76972f53a7d7ad744e3282df6a02d5020f6f08fefa3c07ea3d22
source_summary_hash: 40eec24c4f5eee0e257cd8517846c3ce4be86f2824f0997096cb62d176d836b1
generated_at: '2026-11-16T11:05:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Since the model operates independent of a data network, it’s helpful
  for latency sensitive applications
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  input_hash: a4815b1283935272fb932944e0979fd8b2f56c879d59cc735a71592f05b825cd
---

# Gemini Robotics On-Device: a VLA model that runs locally on robots

The blog introduces Gemini Robotics On-Device, a VLA model optimized to run locally on robots, with general-purpose dexterity and fast task adaptation. Operating independent of a network, it suits latency-sensitive and low-connectivity settings; the blog reports it outperforms other on-device alternatives on out-of-distribution tasks and multi-step instructions. It is the first VLA model Google DeepMind is making available for fine-tuning, adapting to new tasks with as few as 50 to 100 demonstrations, and was further adapted to ALOHA, bi-arm Franka FR3, and the Apptronik Apollo humanoid.

## Practical use

Robot developers can use the accompanying Gemini Robotics SDK to evaluate and fine-tune the model in the MuJoCo simulator for dexterous tasks such as unzipping bags, folding clothes, and industrial belt assembly; access requires signing up through the trusted tester program.

## Evidence and limitations

Performance figures come from Google DeepMind's own evaluations; full comparison details require the technical report. The model was initially released only to a select group of trusted testers, and it was trained for ALOHA robots, requiring further adaptation for other embodiments.

[Source](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices)
