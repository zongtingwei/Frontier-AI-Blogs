# Hindsight Experience Replay: Learning Sparse-Reward Tasks by Relabeling Goals

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/89db330bb254d9c8818c61f2749cbe8f0535e8b487333409c5dc8cd8b3c89a04.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-02-23

The report introduces Hindsight Experience Replay (HER), which retains experience with original goals while relabeling trajectories with goals corresponding to actually reached states and recomputing rewards for off-policy learning, allowing unsuccessful attempts at the original goal to provide training signals; it combines goal-conditioned policies and value functions and requires that achieved goals be recoverable from states and that changing goals leave environment dynamics unchanged. In bit-flipping experiments, standard DQN solves tasks of at most 13 bits, while HER extends this to 50 bits; adding HER to DDPG substantially improves simulated pushing, sliding, and pick-and-place tasks, with sampling four or eight alternative goals from later states in the same episode performing best, although these tested settings do not establish that all reward-shaping methods are ineffective. Physical pick-and-place initially succeeds in only 2/5 trials and reaches 5/5 after simulation retraining with policy-observation noise of 1-centimeter standard deviation; half of grasp-training episodes start from demonstration states with the object already grasped, pushing includes an additional penetration penalty, and physical deployment initializes simulation from visual estimates and sends simulated joint targets to the robot, qualifying the scope of the sparse-reward and transfer results.

## Practical use

The work explains how failed trajectories can be reused to train multigoal policies. Comparisons of final, future, episode, and random goal sampling provide a reference for evaluating the balance between relabeled and original experience.

## Evidence and limitations

HER requires tasks with relabelable goals and recomputable rewards, and the report mainly validates DQN, DDPG, and specific robotic tasks; physical evaluation covers only pick-and-place, with five trials per setting. Simulation training includes demonstration initial states and contact-penetration penalties, so the findings do not imply that every task needs no additional training design or relies entirely on purely binary rewards.

[Source](https://arxiv.org/pdf/1707.01495)
