# Gemini Robotics On-Device: a VLA model that runs locally on robots

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-24

The blog introduces Gemini Robotics On-Device, a VLA model optimized to run locally on robots, with general-purpose dexterity and fast task adaptation. Operating independent of a network, it suits latency-sensitive and low-connectivity settings; the blog reports it outperforms other on-device alternatives on out-of-distribution tasks and multi-step instructions. It is the first VLA model Google DeepMind is making available for fine-tuning, adapting to new tasks with as few as 50 to 100 demonstrations, and was further adapted to ALOHA, bi-arm Franka FR3, and the Apptronik Apollo humanoid.

## Practical use

Robot developers can use the accompanying Gemini Robotics SDK to evaluate and fine-tune the model in the MuJoCo simulator for dexterous tasks such as unzipping bags, folding clothes, and industrial belt assembly; access requires signing up through the trusted tester program.

## Evidence and limitations

Performance figures come from Google DeepMind's own evaluations; full comparison details require the technical report. The model was initially released only to a select group of trusted testers, and it was trained for ALOHA robots, requiring further adaptation for other embodiments.

[Source](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices)
