# Advances in Robot Dexterity: ALOHA Unleashed and DemoStart

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-12

The blog presents two robot dexterity systems. ALOHA Unleashed, built on the ALOHA 2 bi-arm teleoperation platform, uses human demonstration data and a diffusion-based action prediction method (similar to Imagen) to teach a two-armed robot tasks like tying shoelaces, hanging shirts, and repairing another robot. DemoStart trains a multi-fingered hand with reinforcement learning and progressive curricula in the MuJoCo simulator, requiring about 100x fewer simulated demonstrations than real-world learning; it achieved over 98% success across simulation tasks, 97% on real-world cube reorientation and lifting, and 64% on a plug-socket insertion task.

## Practical use

Robotics practitioners can study the concrete approaches to bimanual imitation learning and sim-to-real transfer (domain randomization, progressive curricula), along with measured results on the DEX-EE three-fingered hand and ALOHA 2 hardware.

## Evidence and limitations

Success rates are specific to the tasks and hardware reported (DEX-EE, ALOHA 2) and do not represent general dexterity; the blog itself acknowledges robots remain far from human-level grasping generality.

[Source](https://deepmind.google/blog/advances-in-robot-dexterity)
