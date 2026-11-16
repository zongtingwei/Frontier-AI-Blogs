# SelMo Uses Emergent Behaviors from Curious Exploration for Skill Reuse

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-09-17

SelMo trains a world model off-policy, assigns curiosity rewards based on next-observation prediction error, and updates its policy with MPO. Optimizing curiosity alone led the six-DoF JACO arm to pick up and move cubes, and the 20-DoF OP3 humanoid to stand, balance on one foot, and sit safely, although later policies overwrote earlier behaviors. An experiment retained five random JACO exploration snapshots as auxiliary skills, accelerating learning of “lift the red cube” comparably to a hand-designed reward curriculum.

## Practical use

The study informs skill discovery without task rewards and the preservation of transient exploratory behaviors as pretrained auxiliary skills for hierarchical reinforcement learning.

## Evidence and limitations

Results cover only two simulated continuous-control domains and one JACO downstream task. Reusing random snapshots does not solve automatic identification and retention of useful skills, nor establish effectiveness on real robots or across broad tasks.

[Source](https://deepmind.google/blog/is-curiosity-all-you-need-on-the-utility-of-emergent-behaviours-from-curious-exploration)
