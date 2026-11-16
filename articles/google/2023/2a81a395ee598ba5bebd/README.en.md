# RoboCat Learns Across Robotic Arms Using Self-Generated Data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-20

The blog introduces RoboCat, based on the multimodal model Gato and trained on image-and-action sequences from multiple real and simulated robotic arms. It fine-tunes on human demonstrations and generates additional data through an average of 10,000 practice attempts. It can learn a new task from as few as 100 demonstrations; after 1,000 demonstrations, it achieved an 86% success rate picking up gears with a three-fingered gripper. Training on more diverse tasks more than doubled its initial 36% success rate on previously unseen tasks.

## Practical use

It offers a concrete workflow for studying cross-arm transfer, adaptation from limited demonstrations, and self-generated training data, with potential to reduce human supervision and real-world data collection.

## Evidence and limitations

These are the experiments reported in the blog. The 86% result concerns a specific new arm with 1,000 demonstrations, while the doubled success rate uses 500 demonstrations per unseen task. The experiments do not establish reliability for arbitrary robots, open environments, or long-term autonomous operation.

[Source](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent)
