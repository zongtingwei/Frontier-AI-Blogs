# Learning by playing: SAC-X trains robot control from scratch via scheduled auxiliary tasks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-02-28

The blog introduces Scheduled Auxiliary Control (SAC-X): an agent first learns a set of internal auxiliary tasks that encourage exploration of its sensor space (activating touch sensors, sensing wrist force, maximising joint angles), while a scheduling module trained via meta-learning selects which intention to pursue, exploiting replay-based off-policy learning to benefit from incidental rewards. Evaluations show SAC-X solves stacking and 'tidying up' tasks from scratch in simulation and on a real robot arm, including learning pick-up and placing directly on the real arm without simulation pre-training.

## Practical use

Illustrates an approach to complex control under sparse rewards with minimal prior knowledge, and how auxiliary task design and intention scheduling improve data efficiency; useful reference for robot manipulation and RL research.

## Evidence and limitations

Results are limited to the simulated and lab robot tasks described (paper arXiv:1802.10567); claims of generality are the authors' outlook and are reference value, not broadly validated.

[Source](https://deepmind.google/blog/learning-by-playing)
